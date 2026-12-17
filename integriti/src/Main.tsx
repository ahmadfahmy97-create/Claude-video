import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import timeline from './timeline.json';
import {Captions} from './Captions';
import {Graphic} from './Graphics';

type Zoom = {start: number; scale: number; sec: string};
const zooms = timeline.zooms as Zoom[];
const sections = timeline.sections as {id: string; start: number; end: number}[];
const cuts = timeline.cuts as number[];
const BEAT_SECTIONS = ['vibe', 'epic'];

// slow push-ins / punch-ins on top of the cut (spring between keyframes)
const useZoom = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  let i = -1;
  for (let k = 0; k < zooms.length; k++) if (zooms[k].start <= t + 1e-6) i = k;
  if (i < 0) return 1;
  const cur = zooms[i];
  const prev = i > 0 && zooms[i - 1].sec === cur.sec ? zooms[i - 1].scale : cur.scale;
  const p = spring({frame: frame - Math.round(cur.start * fps), fps, config: {damping: 24, stiffness: 240, mass: 0.6}});
  return prev + (cur.scale - prev) * p;
};

const Footage: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const z = useZoom();
  // beat "bump" on montage cuts, gentle drift everywhere else so no shot feels static
  let bump = 1;
  for (const c of cuts) {
    const f0 = Math.round(c * fps);
    const sec = sections.find((s) => c >= s.start - 1e-6 && c < s.end)?.id ?? '';
    if (BEAT_SECTIONS.includes(sec) && frame >= f0 && frame < f0 + 8) bump = interpolate(frame - f0, [0, 7], [1.05, 1]);
  }
  const drift = 1 + 0.012 * Math.sin(frame / 90);
  return (
    <AbsoluteFill style={{transform: `scale(${z * bump * drift})`, transformOrigin: '50% 38%'}}>
      <OffthreadVideo src={staticFile('footage/base.mp4')} muted />
    </AbsoluteFill>
  );
};

// quick white flash at section changes (pattern interrupt)
const SectionFlash: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  let o = 0;
  for (const s of sections) {
    const f0 = Math.round(s.start * fps);
    if (f0 > 0 && frame >= f0 && frame < f0 + 5) o = interpolate(frame - f0, [0, 4], [0.35, 0]);
  }
  return <AbsoluteFill style={{backgroundColor: 'white', opacity: o, pointerEvents: 'none'}} />;
};

const Grade: React.FC = () => (
  <AbsoluteFill
    style={{
      background:
        'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 58%, rgba(0,0,0,0.26) 100%), linear-gradient(to bottom, rgba(0,0,0,0) 58%, rgba(0,0,0,0.28) 100%)',
    }}
  />
);

export const Main: React.FC = () => {
  const {fps, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const fadeOut = interpolate(frame, [durationInFrames - 12, durationInFrames - 1], [0, 1], {extrapolateLeft: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <Footage />
      <Grade />
      {(timeline.gfx as any[]).map((g, i) => (
        <Sequence key={i} from={Math.round(g.start * fps)} durationInFrames={Math.max(1, Math.round(g.dur * fps))} layout="none">
          <Graphic g={g} />
        </Sequence>
      ))}
      <Captions />
      <SectionFlash />
      <AbsoluteFill style={{backgroundColor: 'black', opacity: fadeOut}} />
      <Audio src={staticFile('audio/mix.wav')} />
    </AbsoluteFill>
  );
};
