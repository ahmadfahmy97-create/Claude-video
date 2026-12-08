import React from 'react';
import {
  AbsoluteFill,
  Audio,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import mainTimeline from './timeline.json';
import {Captions} from './Captions';
import {Graphic} from './Graphics';

type Zoom = {start: number; scale: number; piece: string; ox?: number; oy?: number};
type Piece = {id: string; start: number; end: number; flash?: boolean};
export type Timeline = typeof mainTimeline & {music?: {src: string; from: number; open: number; under: number; loud?: string[]}};

export type EditProps = {timeline: Timeline; footage: string; music: string; musicFrom?: number};

// Closing logo sting (landscape 1920x1080, 5 s, no audio) appended after the edit.
export const CLOSING_FRAMES = 150;

const Ctx = React.createContext<{tl: Timeline; zooms: Zoom[]; pieces: Piece[]; MAIN_FRAMES: number; footage: string}>(null as any);
const useTl = () => React.useContext(Ctx);

const Closing: React.FC = () => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  const w = 920; // keeps the logo clear of the TikTok/IG right-hand buttons
  return (
    <AbsoluteFill style={{backgroundColor: 'black', opacity: o}}>
      <div style={{position: 'absolute', left: 500 - w / 2, top: 940 - (w * 9) / 32, width: w, height: (w * 9) / 16}}>
        <OffthreadVideo src={staticFile('closing/closing.mp4')} muted style={{width: '100%', height: '100%'}} />
      </div>
    </AbsoluteFill>
  );
};

const FadeToBlack: React.FC = () => {
  const frame = useCurrentFrame();
  const {MAIN_FRAMES} = useTl();
  const o = interpolate(frame, [MAIN_FRAMES - 10, MAIN_FRAMES - 1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{backgroundColor: 'black', opacity: o}} />;
};

const useZoom = () => {
  const frame = useCurrentFrame();
  const {zooms} = useTl();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  let i = -1;
  for (let k = 0; k < zooms.length; k++) if (zooms[k].start <= t + 1e-6) i = k;
  if (i < 0) return {scale: 1, ox: 0.5, oy: 0.35};
  const cur = zooms[i];
  const prev = i > 0 && zooms[i - 1].piece === cur.piece ? zooms[i - 1] : {...cur, scale: cur.scale};
  const p = spring({frame: frame - Math.round(cur.start * fps), fps, config: {damping: 22, stiffness: 260, mass: 0.6}});
  const scale = prev.scale + (cur.scale - prev.scale) * p;
  const ox = (prev.ox ?? 0.5) + ((cur.ox ?? 0.5) - (prev.ox ?? 0.5)) * p;
  const oy = (prev.oy ?? 0.35) + ((cur.oy ?? 0.35) - (prev.oy ?? 0.35)) * p;
  return {scale, ox, oy};
};

const Footage: React.FC = () => {
  const frame = useCurrentFrame();
  const {pieces, footage} = useTl();
  const {fps} = useVideoConfig();
  const {scale, ox, oy} = useZoom();
  // little "push" at every new section
  let bump = 1;
  for (const p of pieces) {
    const f0 = Math.round(p.start * fps);
    if (f0 > 0 && frame >= f0 && frame < f0 + 10) bump = interpolate(frame - f0, [0, 9], [1.07, 1], {extrapolateRight: 'clamp'});
  }
  return (
    <AbsoluteFill style={{transform: `scale(${scale * bump})`, transformOrigin: `${ox * 100}% ${oy * 100}%`}}>
      <OffthreadVideo src={staticFile(footage)} muted={false} />
    </AbsoluteFill>
  );
};

const SectionFlash: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const {pieces} = useTl();
  let o = 0;
  for (const p of pieces) {
    if (p.flash === false) continue;
    const f0 = Math.round(p.start * fps);
    if (f0 > 0 && frame >= f0 && frame < f0 + 6) o = interpolate(frame - f0, [0, 5], [0.45, 0]);
  }
  return <AbsoluteFill style={{backgroundColor: 'white', opacity: o, pointerEvents: 'none'}} />;
};

// soft vignette + bottom gradient so captions stay readable on bright footage
const Grade: React.FC = () => (
  <AbsoluteFill
    style={{
      background:
        'radial-gradient(ellipse at 50% 40%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.28) 100%), linear-gradient(to bottom, rgba(0,0,0,0) 55%, rgba(0,0,0,0.30) 100%)',
    }}
  />
);

const musicVolume = (tl: Timeline, pieces: Piece[], MAIN_FRAMES: number, frame: number, fps: number, total: number) => {
  const t = frame / fps;
  const timeline = tl;
  const m = tl.music;
  let d = 99;
  for (const [s, e] of timeline.speech as number[][]) {
    if (t >= s && t <= e) {
      d = 0;
      break;
    }
    d = Math.min(d, Math.abs(t - s), Math.abs(t - e));
  }
  const piece = pieces.find((p) => t >= p.start && t < p.end)?.id;
  const open = m ? (frame >= MAIN_FRAMES ? m.open * 1.1 : (m.loud ?? []).includes(piece ?? '') ? m.open * 1.15 : m.open) : piece === 'react' ? 0.34 : frame >= MAIN_FRAMES ? 0.3 : 0.24;
  const under = m ? m.under : 0.075; // music sits ~-22 dB under the voice
  let v = interpolate(d, [0, 0.35], [under, open], {extrapolateRight: 'clamp'});
  v *= interpolate(frame, [0, 12], [0.6, 1], {extrapolateRight: 'clamp'});
  v *= interpolate(frame, [total - 75, total - 1], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return v;
};

export const Edit: React.FC<EditProps> = ({timeline, footage, music, musicFrom}) => {
  const {fps, durationInFrames} = useVideoConfig();
  const ctx = React.useMemo(
    () => ({tl: timeline, zooms: timeline.zooms as Zoom[], pieces: timeline.pieces as Piece[], MAIN_FRAMES: timeline.durationInFrames, footage}),
    [timeline, footage],
  );
  const {MAIN_FRAMES, pieces} = ctx;
  return (
    <Ctx.Provider value={ctx}>
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <Sequence durationInFrames={MAIN_FRAMES}>
        <Footage />
        <Grade />
        {(timeline.gfx as any[]).map((g, i) => (
          <Sequence key={i} from={Math.round(g.start * fps)} durationInFrames={Math.round(g.dur * fps)} layout="none">
            <Graphic g={g} />
          </Sequence>
        ))}
        <Captions pages={timeline.captions as any} />
        <SectionFlash />
        <FadeToBlack />
      </Sequence>
      <Sequence from={MAIN_FRAMES} durationInFrames={CLOSING_FRAMES}>
        <Closing />
      </Sequence>
      <Sequence from={MAIN_FRAMES + 4} durationInFrames={fps * 5} layout="none">
        <Audio src={staticFile('sfx/impact_logo.mp3')} volume={0.4} />
      </Sequence>

      {(() => {
        const vol = (off: number) => (f: number) => musicVolume(timeline, pieces, MAIN_FRAMES, f + off, fps, durationInFrames);
        const lp = (timeline.music as any)?.loop as {at: number; to: number} | undefined;
        if (!musicFrom || !lp) {
          return <Audio src={staticFile(music)} loop={!musicFrom} startFrom={Math.round((musicFrom ?? 0) * fps)} volume={vol(0)} />;
        }
        // beat- and phrase-aligned jump: play from musicFrom until track time `at`, then continue from `to`
        const cut = Math.round((lp.at - musicFrom) * fps);
        return (
          <>
            <Sequence durationInFrames={cut + 2} layout="none">
              <Audio src={staticFile(music)} startFrom={Math.round(musicFrom * fps)} volume={(f) => vol(0)(f) * (f > cut ? 0.5 : 1)} />
            </Sequence>
            <Sequence from={cut} layout="none">
              <Audio src={staticFile(music)} startFrom={Math.round(lp.to * fps)} volume={(f) => vol(cut)(f) * Math.min(1, (f + 1) / 3)} />
            </Sequence>
          </>
        );
      })()}
      {(timeline.sfx as {name: string; start: number; volume: number}[]).map((s, i) => (
        <Sequence key={`s${i}`} from={Math.round(s.start * fps)} durationInFrames={fps * 6} layout="none">
          <Audio src={staticFile(`sfx/${s.name}.mp3`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
    </Ctx.Provider>
  );
};

export const Main: React.FC = () => <Edit timeline={mainTimeline as Timeline} footage="footage/base.mp4" music="music/m473.mp3" />;
