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
import timeline from './timeline.json';
import {LawasGraphic} from './LawasGraphics';
import {C, CX, MONT, SAFE, SAFE_W, stroke} from '../theme';

type Zoom = {start: number; scale: number; piece: string; ox?: number; oy?: number};
type Word = {text: string; start: number; end: number};
type Page = {kind: string; start: number; end: number; words: Word[]; y?: number};

const tl = timeline as any;
const zooms = tl.zooms as Zoom[];
const sections = tl.pieces as {id: string; start: number; end: number}[];
const cuts = tl.cuts as number[];
const speech = tl.speech as [number, number, string][];
const MAIN_FRAMES: number = tl.durationInFrames;
export const LAWAS_CLOSING_FRAMES = 150;
export const LAWAS_FRAMES = MAIN_FRAMES + LAWAS_CLOSING_FRAMES;
const HOOK_END: number = (tl.beats as {id: string; end: number}[]).find((b) => b.id === 'hook')?.end ?? 0;

// ------------------------------------------------------------------ picture
const useZoom = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  let i = -1;
  for (let k = 0; k < zooms.length; k++) if (zooms[k].start <= t + 1e-6) i = k;
  if (i < 0) return {scale: 1, ox: 0.5, oy: 0.4};
  const cur = zooms[i];
  // a zoom only carries on inside its own beat; outside it we're back to 1
  const beat = (tl.beats as {id: string; start: number; end: number}[]).find((b) => b.id === cur.piece);
  if (beat && t > beat.end + 0.25) return {scale: 1, ox: 0.5, oy: 0.4};
  const prev = i > 0 && zooms[i - 1].piece === cur.piece ? zooms[i - 1] : {...cur, scale: 1};
  const p = spring({frame: frame - Math.round(cur.start * fps), fps, config: {damping: 22, stiffness: 240, mass: 0.6}});
  return {
    scale: prev.scale + (cur.scale - prev.scale) * p,
    ox: (prev.ox ?? 0.5) + ((cur.ox ?? 0.5) - (prev.ox ?? 0.5)) * p,
    oy: (prev.oy ?? 0.4) + ((cur.oy ?? 0.4) - (prev.oy ?? 0.4)) * p,
  };
};

const Footage: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const {scale, ox, oy} = useZoom();
  // slow push across every b-roll shot (hides the jump of a hard cut, keeps the picture alive)
  let c0 = 0;
  let c1 = MAIN_FRAMES / fps;
  for (const c of cuts) {
    if (c <= t) c0 = c;
    else {
      c1 = c;
      break;
    }
  }
  const drift = interpolate(t, [c0, c1], [1.0, 1.045], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // punch at every new section
  let bump = 1;
  for (const s of sections) {
    const f0 = Math.round(s.start * fps);
    if (f0 > 0 && frame >= f0 && frame < f0 + 10) bump = interpolate(frame - f0, [0, 9], [1.08, 1], {extrapolateRight: 'clamp'});
  }
  return (
    <AbsoluteFill style={{transform: `scale(${scale * drift * bump})`, transformOrigin: `${ox * 100}% ${oy * 100}%`}}>
      <OffthreadVideo src={staticFile('lawas/base.mp4')} volume={1} />
    </AbsoluteFill>
  );
};

const Grade: React.FC = () => (
  <AbsoluteFill
    style={{
      background:
        'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.30) 100%), linear-gradient(to bottom, rgba(0,0,0,0) 58%, rgba(0,0,0,0.32) 100%)',
    }}
  />
);

const SectionFlash: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  let o = 0;
  for (const s of sections) {
    const f0 = Math.round(s.start * fps);
    if (f0 > 0 && frame >= f0 && frame < f0 + 6) o = interpolate(frame - f0, [0, 5], [0.5, 0]);
  }
  return <AbsoluteFill style={{backgroundColor: 'white', opacity: o, pointerEvents: 'none'}} />;
};

const FadeToBlack: React.FC = () => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [MAIN_FRAMES - 10, MAIN_FRAMES - 1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{backgroundColor: 'black', opacity: o}} />;
};

// ------------------------------------------------------------------ captions: VO = word highlight, natural sound = quoted
const KEY = /^(FAMA|KPKM|Lawas|Sarawak|MADANI|Pasar|Tani|petani|nelayan|usahawan|adil|berpatutan|terus|dua|ringgit)[.,!?]?$/i;

const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const page = (tl.captions as Page[]).find((p) => t >= p.start && t < p.end);
  if (!page) return null;
  const bite = page.kind === 'bite';
  const f0 = Math.round(page.start * fps);
  const pop = spring({frame: frame - f0, fps, config: {damping: 13, stiffness: 240, mass: 0.5}});
  return (
    <div
      style={{
        position: 'absolute',
        left: CX - SAFE_W / 2,
        width: SAFE_W,
        top: page.y ?? 1300,
        transform: `translateY(-50%) scale(${interpolate(pop, [0, 1], [0.82, 1])})`,
        opacity: interpolate(pop, [0, 0.4], [0, 1], {extrapolateRight: 'clamp'}),
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignContent: 'center',
        gap: '0px 22px',
        textAlign: 'center',
        fontFamily: MONT,
        fontWeight: 900,
        fontSize: bite ? 66 : 68,
        lineHeight: 1.12,
        letterSpacing: -0.5,
        fontStyle: bite ? 'italic' : 'normal',
      }}
    >
      {page.words.map((w, i) => {
        const active = t >= w.start && t < (page.words[i + 1]?.start ?? page.end);
        const spoken = t >= w.start;
        const key = KEY.test(w.text);
        const wp = spring({frame: frame - Math.round(w.start * fps), fps, config: {damping: 12, stiffness: 300, mass: 0.4}});
        const first = i === 0 && bite;
        const last = i === page.words.length - 1 && bite;
        let color: string = C.white;
        if (bite) color = spoken ? C.white : 'rgba(255,255,255,0.55)';
        else if (active) color = C.yellow;
        else if (key && spoken) color = '#B9F6CA';
        return (
          <span
            key={i}
            style={{
              display: 'inline-block',
              color,
              transform: `scale(${!bite && active ? interpolate(wp, [0, 1], [1.0, 1.06]) : 1})`,
              textShadow: '0 6px 18px rgba(0,0,0,0.55)',
              ...stroke(13),
            }}
          >
            {first ? <span style={{color: C.yellow}}>“</span> : null}
            {w.text}
            {last ? <span style={{color: C.yellow}}>”</span> : null}
          </span>
        );
      })}
    </div>
  );
};

// small, honest marker while the voice-over is still the AI scratch track
const DraftLabel: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      left: SAFE.left,
      top: SAFE.top - 10,
      fontFamily: MONT,
      fontWeight: 800,
      fontSize: 24,
      color: 'white',
      background: 'rgba(220,38,38,0.85)',
      padding: '6px 14px',
      borderRadius: 8,
      letterSpacing: 1,
    }}
  >
    PREVIEW • VO SEMENTARA (AI)
  </div>
);

// ------------------------------------------------------------------ closing logo sting
const Closing: React.FC = () => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  const w = 920;
  return (
    <AbsoluteFill style={{backgroundColor: 'black', opacity: o}}>
      <div style={{position: 'absolute', left: 500 - w / 2, top: 940 - (w * 9) / 32, width: w, height: (w * 9) / 16}}>
        <OffthreadVideo src={staticFile('closing/closing.mp4')} muted style={{width: '100%', height: '100%'}} />
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ music: hype in the gaps, tucked well under every voice
const musicVolume = (frame: number, fps: number, total: number) => {
  const t = frame / fps;
  let d = 99;
  let kind = '';
  for (const [s, e, k] of speech) {
    if (t >= s && t <= e) {
      d = 0;
      kind = k;
      break;
    }
    const dd = Math.min(Math.abs(t - s), Math.abs(t - e));
    if (dd < d) {
      d = dd;
      kind = k;
    }
  }
  const open = frame >= MAIN_FRAMES ? 0.34 : 0.3;
  const under = kind === 'bite' ? 0.05 : 0.07; // ~ -23 dB under VO, lower still under the field audio
  let v = interpolate(d, [0, 0.3], [under, open], {extrapolateRight: 'clamp'});
  if (t < HOOK_END) v = 0.045; // cold open: the joke carries it, the beat drops on the title
  v *= interpolate(frame, [total - 60, total - 1], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return v;
};

export const LawasMain: React.FC<{draftLabel?: boolean}> = ({draftLabel = true}) => {
  const {fps, durationInFrames} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <Sequence durationInFrames={MAIN_FRAMES}>
        <Footage />
        <Grade />
        {(tl.gfx as any[]).map((g, i) => (
          <Sequence key={i} from={Math.round(g.start * fps)} durationInFrames={Math.max(1, Math.round(g.dur * fps))} layout="none">
            <LawasGraphic g={g} />
          </Sequence>
        ))}
        <Captions />
        <SectionFlash />
        {draftLabel && tl.scratchVO ? <DraftLabel /> : null}
        <FadeToBlack />
      </Sequence>
      <Sequence from={MAIN_FRAMES} durationInFrames={LAWAS_CLOSING_FRAMES}>
        <Closing />
      </Sequence>
      <Sequence from={MAIN_FRAMES + 4} durationInFrames={fps * 5} layout="none">
        <Audio src={staticFile('sfx/impact_logo.mp3')} volume={0.4} />
      </Sequence>

      <Audio src={staticFile('lawas/vo.wav')} volume={1} />
      <Audio
        src={staticFile('music/m160.mp3')}
        trimBefore={Math.round(tl.musicStart * fps)}
        loop
        volume={(f) => musicVolume(f, fps, durationInFrames)}
      />
      {(tl.sfx as {name: string; start: number; volume: number}[]).map((s, i) => (
        <Sequence key={`s${i}`} from={Math.max(0, Math.round(s.start * fps))} durationInFrames={fps * 6} layout="none">
          <Audio src={staticFile(`sfx/${s.name}.mp3`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
