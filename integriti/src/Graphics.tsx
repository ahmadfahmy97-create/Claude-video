import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {ANTON, C, CX, MONT, SAFE_W, stroke} from './theme';

type G = {type: string; start: number; dur: number; [k: string]: any};

const useAnim = (dur: number, out = 8) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const D = Math.round(dur * fps);
  const enter = spring({frame, fps, config: {damping: 14, stiffness: 200, mass: 0.6}});
  const exit = interpolate(frame, [D - out, D], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return {frame, fps, D, enter, exit};
};

const Box: React.FC<{y: number; children: React.ReactNode; style?: React.CSSProperties}> = ({y, children, style}) => (
  <div
    style={{
      position: 'absolute',
      left: CX - SAFE_W / 2,
      width: SAFE_W,
      top: y,
      transform: 'translateY(-50%)',
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      ...style,
    }}
  >
    {children}
  </div>
);

// small pill label near the top of the safe area
const Kicker: React.FC<{g: G}> = ({g}) => {
  const {enter, exit} = useAnim(g.dur);
  return (
    <Box y={g.y ?? 300} style={{opacity: exit}}>
      <div
        style={{
          fontFamily: MONT,
          fontWeight: 800,
          fontSize: 30,
          letterSpacing: 4,
          color: C.white,
          background: 'rgba(10,10,10,0.55)',
          border: '2px solid rgba(255,255,255,0.75)',
          padding: '10px 24px',
          borderRadius: 40,
          transform: `translateY(${interpolate(enter, [0, 1], [-24, 0])}px)`,
          opacity: enter,
        }}
      >
        {g.text}
      </div>
    </Box>
  );
};

// the hook question: line by line, last keyword in yellow
const Question: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur, 10);
  const beat = 0.6385 * fps;
  return (
    <Box y={g.y ?? 760} style={{opacity: exit}}>
      {(g.lines as string[]).map((line, li) => {
        const s = spring({frame: frame - Math.round(li * beat * 1.5), fps, config: {damping: 12, stiffness: 230, mass: 0.5}});
        return (
          <div
            key={li}
            style={{
              fontFamily: ANTON,
              fontSize: li === g.lines.length - 1 ? 104 : 84,
              lineHeight: 1.08,
              textAlign: 'center',
              color: C.white,
              opacity: s,
              transform: `translateY(${interpolate(s, [0, 1], [40, 0])}px) scale(${interpolate(s, [0, 1], [1.15, 1])})`,
              textShadow: '0 10px 30px rgba(0,0,0,0.55)',
              ...stroke(10),
            }}
          >
            {line.split(' ').map((w, wi) => (
              <span key={wi} style={{color: (g.hi as string[]).includes(w) ? C.yellow : C.white}}>
                {w}{' '}
              </span>
            ))}
          </div>
        );
      })}
    </Box>
  );
};

const Sticker: React.FC<{g: G}> = ({g}) => {
  const {enter, exit} = useAnim(g.dur);
  const white = g.color === 'white';
  return (
    <Box y={g.y ?? 420} style={{opacity: exit}}>
      <div
        style={{
          transform: `rotate(${g.rot ?? -4}deg) scale(${interpolate(enter, [0, 1], [0.4, 1])})`,
          background: white ? C.white : C.yellow,
          color: C.black,
          padding: '14px 30px 10px',
          borderRadius: 16,
          boxShadow: '0 14px 34px rgba(0,0,0,0.4)',
          textAlign: 'center',
        }}
      >
        <div style={{fontFamily: ANTON, fontSize: white ? 58 : 92, lineHeight: 1}}>{g.text}</div>
        {g.sub ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, marginTop: 4}}>{g.sub}</div> : null}
      </div>
    </Box>
  );
};

const Stamp: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur, 6);
  const s = spring({frame, fps, config: {damping: 9, stiffness: 400, mass: 0.6}});
  return (
    <Box y={g.y ?? 330} style={{opacity: exit}}>
      <div
        style={{
          transform: `rotate(-9deg) scale(${interpolate(s, [0, 1], [2.4, 1])})`,
          opacity: interpolate(s, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
          border: `10px solid ${C.red}`,
          color: C.red,
          fontFamily: ANTON,
          fontSize: 124,
          lineHeight: 1,
          padding: '10px 40px 4px',
          borderRadius: 18,
          background: 'rgba(255,255,255,0.88)',
          letterSpacing: 4,
        }}
      >
        {g.text}
      </div>
    </Box>
  );
};

const Flash: React.FC<{g: G}> = ({g}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const o = interpolate(frame, [0, 2, Math.round(g.dur * fps)], [0, 0.9, 0], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{backgroundColor: 'white', opacity: o}} />;
};

// final card: closing line + theme, minimal
const EndCard: React.FC<{g: G}> = ({g}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const dim = interpolate(frame, [0, 12], [0, 1], {extrapolateRight: 'clamp'});
  const a = spring({frame: frame - 4, fps, config: {damping: 16, stiffness: 140}});
  const b = spring({frame: frame - 34, fps, config: {damping: 16, stiffness: 140}});
  const c = spring({frame: frame - 70, fps, config: {damping: 18, stiffness: 120}});
  const line: React.CSSProperties = {fontFamily: MONT, fontWeight: 800, fontSize: 66, lineHeight: 1.18, textAlign: 'center', color: C.white};
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{backdropFilter: `blur(${dim * 10}px)`, background: `rgba(5,10,20,${dim * 0.62})`}} />
      <Box y={760}>
        <div style={{...line, opacity: a, transform: `translateY(${interpolate(a, [0, 1], [30, 0])}px)`}}>
          Integriti bukan tentang
          <br />
          siapa yang melihat.
        </div>
        <div style={{...line, marginTop: 34, opacity: b, transform: `translateY(${interpolate(b, [0, 1], [30, 0])}px)`}}>
          Tetapi siapa kita ketika
          <br />
          <span style={{color: C.yellow}}>tiada siapa melihat.</span>
        </div>
      </Box>
      <Box y={1180} style={{opacity: c}}>
        <div style={{width: interpolate(c, [0, 1], [0, 220]), height: 4, background: C.yellow, borderRadius: 2}} />
        <div style={{fontFamily: MONT, fontWeight: 400, fontSize: 44, letterSpacing: 10, color: C.white, marginTop: 30}}>
          INTEGRITI KITA, NILAI KITA
        </div>
        <div style={{fontFamily: MONT, fontWeight: 700, fontSize: 28, letterSpacing: 6, color: 'rgba(255,255,255,0.7)', marginTop: 16}}>
          HARI INTEGRITI FAMA 2026
        </div>
      </Box>
    </AbsoluteFill>
  );
};

export const Graphic: React.FC<{g: G}> = ({g}) => {
  switch (g.type) {
    case 'kicker':
      return <Kicker g={g} />;
    case 'question':
      return <Question g={g} />;
    case 'sticker':
      return <Sticker g={g} />;
    case 'stamp':
      return <Stamp g={g} />;
    case 'flash':
      return <Flash g={g} />;
    case 'endcard':
      return <EndCard g={g} />;
    default:
      return null;
  }
};
