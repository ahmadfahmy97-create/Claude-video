import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import timeline from './timeline.json';
import {C, CX, MONT, SAFE_W, stroke} from './theme';

type Word = {text: string; s: number; e: number; hi: boolean};
type Page = {start: number; end: number; words: Word[]; y?: number};

// Montserrat ExtraBold, white with black outline, keywords in yellow, the spoken word pops.
export const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const page = (timeline.captions as Page[]).find((p) => t >= p.start && t < p.end);
  if (!page) return null;
  const f0 = Math.round(page.start * fps);
  const pop = spring({frame: frame - f0, fps, config: {damping: 14, stiffness: 260, mass: 0.5}});
  const y = page.y ?? 1290;
  return (
    <div
      style={{
        position: 'absolute',
        left: CX - SAFE_W / 2,
        width: SAFE_W,
        top: y,
        transform: `translateY(-50%) scale(${interpolate(pop, [0, 1], [0.85, 1])})`,
        opacity: interpolate(pop, [0, 0.35], [0, 1], {extrapolateRight: 'clamp'}),
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignContent: 'center',
        gap: '2px 26px',
        textAlign: 'center',
        fontFamily: MONT,
        fontWeight: 800,
        fontSize: 64,
        lineHeight: 1.14,
        letterSpacing: -0.5,
      }}
    >
      {page.words.map((w, i) => {
        const spoken = t >= w.s - 0.02;
        const active = spoken && t < (page.words[i + 1]?.s ?? page.end);
        const wp = spring({frame: frame - Math.round(w.s * fps), fps, config: {damping: 11, stiffness: 320, mass: 0.4}});
        const scale = spoken ? interpolate(wp, [0, 1], [1.08, 1]) : 1;
        return (
          <span
            key={i}
            style={{
              display: 'inline-block',
              color: w.hi ? C.yellow : C.white,
              opacity: spoken ? 1 : 0.55,
              transform: `scale(${active ? scale * 1.03 : scale})`,
              textShadow: '0 6px 18px rgba(0,0,0,0.5)',
              ...stroke(10),
            }}
          >
            {w.text}
          </span>
        );
      })}
    </div>
  );
};
