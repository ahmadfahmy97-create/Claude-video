import React from 'react';
import {AbsoluteFill, Img, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ANTON, C, CX, MONT, SAFE, SAFE_W, stroke} from './theme';

type G = {type: string; start: number; dur: number; y?: number; [k: string]: any};

const useAnim = (dur: number, out = 8) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const D = Math.round(dur * fps);
  const enter = spring({frame, fps, config: {damping: 13, stiffness: 190, mass: 0.7}});
  const exit = interpolate(frame, [D - out, D], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return {frame, fps, D, enter, exit};
};

const Centered: React.FC<{y: number; children: React.ReactNode; style?: React.CSSProperties}> = ({y, children, style}) => (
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

const Check: React.FC<{size?: number; color?: string; bg?: string}> = ({size = 46, color = 'white', bg = C.green}) => (
  <svg width={size} height={size} viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="23" fill={bg} />
    <path d="M14 25 l7 7 l14 -15" stroke={color} strokeWidth="5.5" fill="none" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const Pin: React.FC<{size?: number}> = ({size = 64}) => (
  <svg width={size} height={size} viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="24" fill={C.green} />
    <path d="M24 11c-5.5 0-9.5 4.2-9.5 9.4 0 7 9.5 16.6 9.5 16.6s9.5-9.6 9.5-16.6c0-5.2-4-9.4-9.5-9.4z" fill="white" />
    <circle cx="24" cy="20.6" r="3.6" fill={C.green} />
  </svg>
);

// ------------------------------------------------------------------------------ pieces
const Headline: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  const words: string[] = g.text.split(' ');
  return (
    <Centered y={g.y ?? 390} style={{opacity: exit}}>
      <div
        style={{
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: 36,
          letterSpacing: 2,
          color: C.black,
          background: C.yellow,
          padding: '10px 22px',
          borderRadius: 12,
          transform: `translateY(${interpolate(enter, [0, 1], [-40, 0])}px) rotate(-2deg)`,
          opacity: enter,
          boxShadow: '0 8px 24px rgba(0,0,0,0.35)',
        }}
      >
        {g.kicker}
      </div>
      <div style={{display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '0 16px', marginTop: 14, maxWidth: SAFE_W}}>
        {words.map((w, i) => {
          if (w === '|') return <div key={i} style={{flexBasis: '100%', height: 0}} />;
          const s = spring({frame: frame - 3 - i * 2, fps, config: {damping: 12, stiffness: 220, mass: 0.5}});
          const hi = w === 'SARA';
          return (
            <span
              key={i}
              style={{
                fontFamily: ANTON,
                fontSize: hi ? 104 : 84,
                lineHeight: 1.05,
                color: hi ? C.yellow : C.white,
                transform: `translateY(${interpolate(s, [0, 1], [50, 0])}px) scale(${interpolate(s, [0, 1], [0.6, 1])})`,
                opacity: s,
                textShadow: '0 8px 22px rgba(0,0,0,0.6)',
                ...stroke(12),
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
    </Centered>
  );
};

const BigStat: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  const slam = spring({frame, fps, config: {damping: 9, stiffness: 260, mass: 0.6}});
  const shake = frame < 8 ? Math.sin(frame * 2.2) * (8 - frame) * 1.6 : 0;
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit, transform: `translateY(-50%) translateX(${shake}px)`}}>
      <div
        style={{
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: 38,
          color: 'white',
          background: C.green,
          padding: '8px 24px',
          borderRadius: 999,
          letterSpacing: 1.5,
          opacity: enter,
          boxShadow: '0 6px 18px rgba(0,0,0,0.35)',
        }}
      >
        {g.bottom}
      </div>
      <div
        style={{
          fontFamily: ANTON,
          fontSize: g.value.length > 4 ? 170 : 230,
          lineHeight: 1,
          color: C.yellow,
          transform: `scale(${interpolate(slam, [0, 1], [2.4, 1])}) rotate(${interpolate(slam, [0, 1], [-10, -3])}deg)`,
          opacity: interpolate(slam, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
          textShadow: '0 14px 40px rgba(0,0,0,0.55)',
          ...stroke(18),
        }}
      >
        {g.value}
      </div>
      <div style={{fontFamily: ANTON, fontSize: 64, color: 'white', marginTop: -6, opacity: enter, ...stroke(10)}}>{g.top}</div>
    </Centered>
  );
};

const Location: React.FC<{g: G}> = ({g}) => {
  const {enter, exit} = useAnim(g.dur);
  return (
    <div
      style={{
        position: 'absolute',
        left: SAFE.left,
        top: g.y ?? 1080,
        transform: `translateY(-50%) translateX(${interpolate(enter, [0, 1], [-700, 0])}px)`,
        opacity: exit,
        display: 'flex',
        alignItems: 'center',
        gap: 18,
        background: 'rgba(255,255,255,0.96)',
        padding: '16px 30px 16px 16px',
        borderRadius: 999,
        boxShadow: '0 12px 30px rgba(0,0,0,0.35)',
        maxWidth: SAFE_W,
      }}
    >
      <Pin size={74} />
      <div>
        <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 46, color: C.black, lineHeight: 1.05}}>{g.title}</div>
        <div style={{fontFamily: MONT, fontWeight: 700, fontSize: 34, color: C.green}}>{g.sub}</div>
      </div>
    </div>
  );
};

const Combo: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div
        style={{
          width: 640,
          background: 'white',
          borderRadius: 32,
          overflow: 'hidden',
          boxShadow: '0 18px 50px rgba(0,0,0,0.45)',
          transform: `scale(${interpolate(enter, [0, 1], [0.6, 1])}) rotate(${interpolate(enter, [0, 1], [6, -1.5])}deg)`,
          opacity: enter,
        }}
      >
        <div style={{background: C.green, padding: '18px 0', textAlign: 'center', fontFamily: ANTON, fontSize: 58, color: C.yellow, letterSpacing: 1}}>
          {g.title}
        </div>
        <div style={{padding: '18px 34px 24px'}}>
          {(g.items as string[]).map((it, i) => {
            const s = spring({frame: frame - 8 - i * 6, fps, config: {damping: 13, stiffness: 220}});
            return (
              <div
                key={i}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 18,
                  padding: '8px 0',
                  opacity: s,
                  transform: `translateX(${interpolate(s, [0, 1], [60, 0])}px)`,
                }}
              >
                <Check size={44} />
                <span style={{fontFamily: MONT, fontWeight: 800, fontSize: 42, color: C.black}}>{it}</span>
              </div>
            );
          })}
        </div>
      </div>
    </Centered>
  );
};

const Confetti: React.FC<{seed: string}> = ({seed}) => {
  const frame = useCurrentFrame();
  const colors = [C.yellow, C.green, '#FFFFFF', C.red, '#38BDF8'];
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {new Array(70).fill(0).map((_, i) => {
        const ang = random(`${seed}a${i}`) * Math.PI * 2;
        const sp = 18 + random(`${seed}s${i}`) * 26;
        const t = frame;
        const x = CX + Math.cos(ang) * sp * t;
        const y = 760 + Math.sin(ang) * sp * t * 0.8 + 0.9 * t * t;
        const rot = random(`${seed}r${i}`) * 360 + t * 14;
        const o = interpolate(t, [0, 30, 50], [1, 1, 0], {extrapolateRight: 'clamp'});
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x,
              top: y,
              width: 16,
              height: 26,
              background: colors[i % colors.length],
              transform: `rotate(${rot}deg)`,
              opacity: o,
              borderRadius: 3,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

const Stamp: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur);
  const s = spring({frame, fps, config: {damping: 10, stiffness: 280, mass: 0.7}});
  return (
    <>
      {g.confetti ? <Confetti seed={g.text} /> : null}
      <Centered y={g.y ?? 420} style={{opacity: exit}}>
        <div
          style={{
            fontFamily: ANTON,
            fontSize: 108,
            color: C.yellow,
            padding: '10px 36px',
            border: `10px solid ${C.yellow}`,
            borderRadius: 26,
            background: 'rgba(6,78,59,0.88)',
            transform: `scale(${interpolate(s, [0, 1], [3, 1])}) rotate(-7deg)`,
            opacity: interpolate(s, [0, 0.25], [0, 1], {extrapolateRight: 'clamp'}),
            boxShadow: '0 16px 50px rgba(0,0,0,0.5)',
            whiteSpace: 'nowrap',
          }}
        >
          {g.text}
        </div>
      </Centered>
    </>
  );
};

const Price: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  const sf = Math.round(g.strikeAt * fps);
  const strike = interpolate(frame, [sf, sf + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const n = spring({frame: frame - sf - 2, fps, config: {damping: 9, stiffness: 240, mass: 0.6}});
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 34}}>
        <div style={{position: 'relative', opacity: enter, transform: `scale(${interpolate(enter, [0, 1], [0.5, 1])})`}}>
          <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: 'white', textAlign: 'center', ...stroke(7)}}>{g.oldLabel ?? 'HARGA PASARAN'}</div>
          <div style={{fontFamily: ANTON, fontSize: 130, color: 'white', lineHeight: 1, opacity: interpolate(strike, [0, 1], [1, 0.75]), ...stroke(14)}}>
            {g.old}
          </div>
          <div
            style={{
              position: 'absolute',
              left: -10,
              top: 100,
              height: 16,
              width: `${strike * 112}%`,
              background: C.red,
              borderRadius: 8,
              transform: 'rotate(-12deg)',
              transformOrigin: 'left center',
              boxShadow: '0 3px 10px rgba(0,0,0,0.5)',
            }}
          />
        </div>
        <div style={{opacity: interpolate(n, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}), transform: `scale(${interpolate(n, [0, 1], [2, 1])}) rotate(-4deg)`}}>
          <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 34, color: C.black, background: C.yellow, borderRadius: 10, padding: '4px 14px', textAlign: 'center'}}>
            {g.newLabel ?? 'HARGA AGRO MADANI'}
          </div>
          <div style={{fontFamily: ANTON, fontSize: 190, color: C.yellow, lineHeight: 1, textShadow: '0 12px 30px rgba(0,0,0,0.5)', ...stroke(16)}}>{g.new}</div>
        </div>
      </div>
    </Centered>
  );
};

const Tag: React.FC<{g: G}> = ({g}) => {
  const {enter, exit} = useAnim(g.dur);
  return (
    <div
      style={{
        position: 'absolute',
        left: SAFE.left,
        top: g.y ?? 300,
        transform: `translateY(-50%) translateX(${interpolate(enter, [0, 1], [-600, 0])}px)`,
        opacity: exit,
        display: 'flex',
        alignItems: 'stretch',
        boxShadow: '0 10px 26px rgba(0,0,0,0.4)',
        borderRadius: 12,
        overflow: 'hidden',
      }}
    >
      <div style={{width: 14, background: C.yellow}} />
      <div style={{background: 'rgba(11,11,11,0.82)', padding: '12px 24px', fontFamily: MONT, fontWeight: 900, fontSize: 36, color: 'white', letterSpacing: 1.5}}>
        {g.text}
      </div>
    </div>
  );
};

const Calendar: React.FC<{g: G}> = ({g}) => {
  const {enter, exit} = useAnim(g.dur);
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 30}}>
        <div style={{fontFamily: ANTON, fontSize: 96, color: 'white', opacity: enter, transform: `translateX(${interpolate(enter, [0, 1], [-80, 0])}px)`, ...stroke(12)}}>
          MULAI
        </div>
        <div
          style={{
            width: 280,
            borderRadius: 28,
            overflow: 'hidden',
            background: 'white',
            boxShadow: '0 18px 46px rgba(0,0,0,0.5)',
            transform: `perspective(900px) rotateX(${interpolate(enter, [0, 1], [-95, 0])}deg)`,
            transformOrigin: 'top center',
          }}
        >
          <div style={{background: C.red, color: 'white', fontFamily: MONT, fontWeight: 900, fontSize: 40, textAlign: 'center', padding: '10px 0'}}>{g.month}</div>
          <div style={{fontFamily: ANTON, fontSize: 170, color: C.black, textAlign: 'center', lineHeight: 1.05}}>{g.day}</div>
          <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 40, color: C.green, textAlign: 'center', paddingBottom: 12}}>{g.year}</div>
        </div>
      </div>
    </Centered>
  );
};

const Sara: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  const c = spring({frame: frame - 8, fps, config: {damping: 9, stiffness: 260}});
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          gap: 26,
          background: 'linear-gradient(135deg, #065F46 0%, #16A34A 100%)',
          borderRadius: 34,
          padding: '24px 40px',
          boxShadow: '0 18px 50px rgba(0,0,0,0.45)',
          border: '5px solid rgba(255,255,255,0.85)',
          transform: `scale(${interpolate(enter, [0, 1], [0.5, 1])})`,
          opacity: enter,
          maxWidth: SAFE_W,
        }}
      >
        <div style={{transform: `scale(${c})`}}>
          <Check size={110} bg={C.yellow} color={C.deep} />
        </div>
        <div>
          <div style={{fontFamily: ANTON, fontSize: 120, color: 'white', lineHeight: 1}}>{g.title}</div>
          <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 40, color: C.yellow, lineHeight: 1.15, maxWidth: 520}}>{g.sub}</div>
        </div>
      </div>
    </Centered>
  );
};

const Checklist: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur);
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 38, color: 'white', marginBottom: 10, letterSpacing: 1, ...stroke(8)}}>{g.title ?? 'UNTUNG BERSAMA'}</div>
      <div style={{display: 'flex', gap: 16, flexWrap: 'wrap', justifyContent: 'center'}}>
        {(g.items as [string, number][]).map(([name, at], i) => {
          const f = Math.round((at - g.start) * fps);
          const s = spring({frame: frame - f, fps, config: {damping: 11, stiffness: 260, mass: 0.5}});
          return (
            <div
              key={i}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 10,
                background: 'white',
                borderRadius: 999,
                padding: '10px 22px 10px 10px',
                boxShadow: '0 10px 24px rgba(0,0,0,0.35)',
                transform: `scale(${s})`,
                opacity: s,
              }}
            >
              {g.icon === 'q' ? (
                <div style={{width: 46, height: 46, borderRadius: '50%', background: C.yellow, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: ANTON, fontSize: 34, color: C.black}}>?</div>
              ) : (
                <Check size={46} />
              )}
              <span style={{fontFamily: MONT, fontWeight: 900, fontSize: 36, color: C.black}}>{name}</span>
            </div>
          );
        })}
      </div>
    </Centered>
  );
};

const Warning: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur);
  const s = spring({frame, fps, config: {damping: 10, stiffness: 260, mass: 0.6}});
  const shake = frame < 12 ? Math.sin(frame * 2.6) * (12 - frame) * 1.3 : 0;
  const blink = frame % 16 < 8 ? 1 : 0.75;
  return (
    <Centered y={g.y ?? 400} style={{opacity: exit}}>
      <div
        style={{
          padding: 12,
          borderRadius: 26,
          background: `repeating-linear-gradient(-45deg, ${C.yellow} 0 26px, #111 26px 52px)`,
          transform: `translateX(${shake}px) scale(${interpolate(s, [0, 1], [1.8, 1])})`,
          opacity: interpolate(s, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
          boxShadow: '0 18px 50px rgba(0,0,0,0.5)',
        }}
      >
        <div style={{background: `rgba(220,38,38,${blink})`, borderRadius: 16, padding: '16px 40px', textAlign: 'center'}}>
          <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 36, color: C.yellow, letterSpacing: 3}}>⚠ AMARAN CUACA</div>
          <div style={{fontFamily: ANTON, fontSize: 116, color: 'white', lineHeight: 1.05}}>{g.text}</div>
          <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 34, color: 'white'}}>{g.sub}</div>
        </div>
      </div>
    </Centered>
  );
};

const Heat: React.FC<{g: G}> = ({g}) => {
  const {frame, D} = useAnim(g.dur);
  const o = interpolate(frame, [0, 10, D - 10, D], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const pulse = 0.85 + Math.sin(frame / 6) * 0.15;
  return (
    <AbsoluteFill style={{opacity: o, pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'linear-gradient(to bottom, rgba(255,120,20,0.55), rgba(255,60,0,0.12) 60%, rgba(255,140,0,0.35))', mixBlendMode: 'overlay'}} />
      <div
        style={{
          position: 'absolute',
          right: 120,
          top: 250,
          width: 260,
          height: 260,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(255,240,180,0.95) 0%, rgba(255,170,40,0.55) 45%, rgba(255,120,0,0) 72%)',
          transform: `scale(${pulse})`,
          mixBlendMode: 'screen',
        }}
      />
    </AbsoluteFill>
  );
};

const Question: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur, 5);
  const len: number = g.text.length;
  const chars = Math.floor(interpolate(frame, [0, Math.round(0.55 * fps)], [0, len], {extrapolateRight: 'clamp'}));
  return (
    <Centered y={g.y ?? 400} style={{opacity: exit}}>
      <div style={{fontFamily: ANTON, fontSize: 112, color: 'white', textAlign: 'center', lineHeight: 1.05, ...stroke(14)}}>
        {g.text.slice(0, chars).replace('?', '')}
        {chars >= g.text.length ? <span style={{color: C.yellow}}>?</span> : null}
      </div>
    </Centered>
  );
};

const EndCard: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter} = useAnim(g.dur, 1);
  const cta = spring({frame: frame - 12, fps, config: {damping: 11, stiffness: 200}});
  const pulse = 1 + Math.max(0, Math.sin((frame - 20) / 5)) * 0.05;
  return (
    <Centered y={g.y ?? 1060}>
      <div
        style={{
          width: SAFE_W - 20,
          background: 'linear-gradient(160deg, rgba(6,78,59,0.95), rgba(22,163,74,0.95))',
          borderRadius: 36,
          padding: '30px 34px',
          boxShadow: '0 20px 60px rgba(0,0,0,0.5)',
          transform: `translateY(${interpolate(enter, [0, 1], [300, 0])}px)`,
          opacity: enter,
          textAlign: 'center',
          border: '4px solid rgba(255,255,255,0.7)',
        }}
      >
        <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 38, color: C.yellow, letterSpacing: 1.5}}>{g.line1.toUpperCase()}</div>
        <div style={{fontFamily: ANTON, fontSize: 82, color: 'white', lineHeight: 1.08, marginTop: 6}}>{g.line2.toUpperCase()}</div>
        <div
          style={{
            display: 'inline-block',
            marginTop: 20,
            background: C.yellow,
            color: C.black,
            fontFamily: MONT,
            fontWeight: 900,
            fontSize: 38,
            padding: '14px 30px',
            borderRadius: 999,
            transform: `scale(${cta * pulse})`,
          }}
        >
          {g.cta}
        </div>
      </div>
    </Centered>
  );
};

const Sticker: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur, 6);
  const s = spring({frame, fps, config: {damping: 7, stiffness: 300, mass: 0.5}});
  const wiggle = Math.sin(frame / 2.5) * 8 * Math.max(0, 1 - frame / 20);
  return (
    <Centered y={g.y ?? 420} style={{opacity: exit}}>
      <div
        style={{
          width: 170,
          height: 170,
          borderRadius: '50%',
          background: 'white',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: 112,
          boxShadow: '0 12px 34px rgba(0,0,0,0.4)',
          border: `8px solid ${C.yellow}`,
          transform: `scale(${s}) rotate(${-10 + wiggle}deg)`,
        }}
      >
        {g.emoji}
      </div>
    </Centered>
  );
};

// ------------------------------------------------------------------ chapter title (bab)
const Chapter: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur, 7);
  const wipe = spring({frame: frame - 2, fps, config: {damping: 16, stiffness: 170, mass: 0.7}});
  const sub = spring({frame: frame - 7, fps, config: {damping: 12, stiffness: 220, mass: 0.5}});
  const em = spring({frame: frame - 5, fps, config: {damping: 7, stiffness: 300, mass: 0.5}});
  return (
    <Centered y={g.y ?? 400} style={{opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
        <div
          style={{
            fontFamily: ANTON,
            fontSize: 74,
            color: C.black,
            background: C.yellow,
            borderRadius: 16,
            padding: '0 18px',
            lineHeight: 1.2,
            transform: `scale(${interpolate(enter, [0, 1], [0.3, 1])}) rotate(-6deg)`,
            opacity: enter,
            boxShadow: '0 10px 26px rgba(0,0,0,0.4)',
          }}
        >
          {g.num}
        </div>
        <div style={{overflow: 'hidden', padding: '6px 10px'}}>
          <div
            style={{
              fontFamily: ANTON,
              fontSize: g.title.length > 13 ? 92 : 108,
              lineHeight: 1.02,
              color: 'white',
              whiteSpace: 'nowrap',
              transform: `translateX(${interpolate(wipe, [0, 1], [-520, 0])}px)`,
              textShadow: '0 10px 30px rgba(0,0,0,0.55)',
              ...stroke(14),
            }}
          >
            {g.title}
          </div>
        </div>
        {g.emoji ? (
          <div style={{fontSize: 84, transform: `scale(${em}) rotate(${interpolate(em, [0, 1], [-40, 8])}deg)`}}>{g.emoji}</div>
        ) : null}
      </div>
      <div
        style={{
          marginTop: 8,
          fontFamily: MONT,
          fontWeight: 800,
          fontSize: 36,
          color: 'white',
          background: 'rgba(6,78,59,0.92)',
          borderLeft: `10px solid ${C.yellow}`,
          padding: '8px 22px',
          borderRadius: 10,
          opacity: sub,
          transform: `translateY(${interpolate(sub, [0, 1], [30, 0])}px)`,
          boxShadow: '0 8px 20px rgba(0,0,0,0.35)',
          whiteSpace: 'nowrap',
        }}
      >
        {g.sub}
      </div>
    </Centered>
  );
};

// ------------------------------------------------------------------ name strip (lower third)
const LowerThird: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur, 8);
  const bar = spring({frame, fps, config: {damping: 18, stiffness: 160, mass: 0.8}});
  const t1 = spring({frame: frame - 5, fps, config: {damping: 15, stiffness: 200, mass: 0.6}});
  const t2 = spring({frame: frame - 10, fps, config: {damping: 15, stiffness: 200, mass: 0.6}});
  return (
    <div style={{position: 'absolute', left: SAFE.left, top: g.y ?? 1180, transform: 'translateY(-50%)', opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'stretch', boxShadow: '0 14px 34px rgba(0,0,0,0.45)', borderRadius: 14, overflow: 'hidden', clipPath: `inset(0 ${(1 - bar) * 100}% 0 0)`}}>
        <div style={{width: 16, background: `linear-gradient(${C.orange}, ${C.red})`}} />
        <div style={{background: 'rgba(255,255,255,0.97)', padding: '14px 30px 12px 24px'}}>
          <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 50, color: C.deep, lineHeight: 1.05, letterSpacing: 0.5, opacity: t1, transform: `translateX(${interpolate(t1, [0, 1], [-40, 0])}px)`}}>
            {g.name}
          </div>
          <div style={{fontFamily: MONT, fontWeight: 700, fontSize: 30, color: C.black, opacity: t2 * 0.85, transform: `translateX(${interpolate(t2, [0, 1], [-40, 0])}px)`}}>
            {g.role}
          </div>
        </div>
      </div>
    </div>
  );
};

// ------------------------------------------------------------------ camera flash + viewfinder (photo session)
const PhotoFlash: React.FC<{g: G}> = ({g}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const shots: number[] = g.shots ?? [0];
  let o = 0;
  for (const s of shots) {
    const f0 = Math.round(s * fps);
    if (frame >= f0 && frame < f0 + 7) o = Math.max(o, interpolate(frame - f0, [0, 6], [0.85, 0]));
  }
  const vf = interpolate(frame, [0, 6], [1.12, 1], {extrapolateRight: 'clamp'});
  const corner = (r: number): React.CSSProperties => ({
    position: 'absolute', width: 90, height: 90, borderColor: 'rgba(255,255,255,0.9)', borderStyle: 'solid', borderWidth: 0,
    ...(r === 0 ? {left: 0, top: 0, borderLeftWidth: 8, borderTopWidth: 8} : r === 1 ? {right: 0, top: 0, borderRightWidth: 8, borderTopWidth: 8} : r === 2 ? {left: 0, bottom: 0, borderLeftWidth: 8, borderBottomWidth: 8} : {right: 0, bottom: 0, borderRightWidth: 8, borderBottomWidth: 8}),
  });
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left + 10, top: SAFE.top + 20, width: SAFE_W - 20, height: SAFE.bottom - SAFE.top - 40, transform: `scale(${vf})`}}>
        {[0, 1, 2, 3].map((r) => <div key={r} style={corner(r)} />)}
        <div style={{position: 'absolute', right: 20, top: 18, display: 'flex', alignItems: 'center', gap: 10, fontFamily: MONT, fontWeight: 900, fontSize: 30, color: 'white', ...stroke(6)}}>
          <div style={{width: 22, height: 22, borderRadius: '50%', background: C.red, opacity: Math.floor(frame / 8) % 2 ? 1 : 0.3}} />
          {g.label ?? 'SESI BERGAMBAR'}
        </div>
      </div>
      <AbsoluteFill style={{backgroundColor: 'white', opacity: o}} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ campaign reveal (full-screen cutaway: footage blurred behind the poster)
const Campaign: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, D} = useAnim(g.dur);
  const inS = spring({frame, fps, config: {damping: 14, stiffness: 150, mass: 0.8}});
  const out = interpolate(frame, [D - 7, D], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const drift = interpolate(frame, [0, D], [1, 1.05]);
  const shine = interpolate(frame, [10, 30], [-120, 220], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const W = 620; // poster 853x1280 -> 620x930, inside the safe band
  const prices: [string, number][] = g.prices ?? [];
  return (
    <AbsoluteFill style={{opacity: out}}>
      <AbsoluteFill
        style={{
          backdropFilter: 'blur(26px) saturate(1.2)',
          WebkitBackdropFilter: 'blur(26px) saturate(1.2)',
          background: 'radial-gradient(ellipse at 50% 40%, rgba(6,78,59,0.35), rgba(6,78,59,0.85))',
          opacity: interpolate(frame, [0, 6], [0, 1], {extrapolateRight: 'clamp'}),
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: CX - W / 2,
          top: 250,
          width: W,
          height: (W * 1280) / 853,
          borderRadius: 26,
          overflow: 'hidden',
          border: '6px solid white',
          boxShadow: '0 30px 80px rgba(0,0,0,0.6)',
          transform: `translateY(${interpolate(inS, [0, 1], [1400, 0])}px) rotate(${interpolate(inS, [0, 1], [14, -2])}deg) scale(${drift})`,
        }}
      >
        <Img src={staticFile('campaign/super_jimat.jpg')} style={{width: '100%', height: '100%'}} />
        <div
          style={{
            position: 'absolute',
            top: 0,
            bottom: 0,
            left: `${shine}%`,
            width: '35%',
            background: 'linear-gradient(100deg, rgba(255,255,255,0), rgba(255,255,255,0.55), rgba(255,255,255,0))',
            transform: 'skewX(-18deg)',
          }}
        />
      </div>
      {g.title ? (
        <div
          style={{
            position: 'absolute', left: CX - SAFE_W / 2, width: SAFE_W, top: 1196, textAlign: 'center', fontFamily: ANTON, fontSize: 84, lineHeight: 1,
            color: C.yellow, letterSpacing: 2, textShadow: '0 10px 26px rgba(0,0,0,0.6)', ...stroke(12),
            transform: `scale(${interpolate(spring({frame: frame - 4, fps, config: {damping: 10, stiffness: 240, mass: 0.6}}), [0, 1], [1.8, 1])})`,
            opacity: interpolate(frame, [4, 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
          }}
        >
          {g.title}
        </div>
      ) : null}
      <div style={{position: 'absolute', left: CX - SAFE_W / 2, width: SAFE_W, top: g.title ? 1300 : 1250, display: 'flex', justifyContent: 'center', gap: 22}}>
        {prices.map(([p, at], i) => {
          const f = Math.round((at - g.start) * fps);
          const s = spring({frame: frame - f, fps, config: {damping: 8, stiffness: 300, mass: 0.5}});
          return (
            <div
              key={i}
              style={{
                fontFamily: ANTON,
                fontSize: 96,
                lineHeight: 1.1,
                color: 'white',
                background: C.red,
                border: `6px solid ${C.yellow}`,
                borderRadius: 22,
                padding: '0 24px',
                boxShadow: '0 14px 30px rgba(0,0,0,0.5)',
                transform: `scale(${interpolate(s, [0, 1], [2.2, 1])}) rotate(${i % 2 ? 4 : -4}deg)`,
                opacity: interpolate(s, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
              }}
            >
              {p}
            </div>
          );
        })}
      </div>
      {g.note ? (
        <div style={{position: 'absolute', left: CX - SAFE_W / 2, width: SAFE_W, top: 1410, textAlign: 'center', fontFamily: MONT, fontWeight: 800, fontSize: 34, color: 'white', opacity: interpolate(frame, [g.noteAt ? Math.round((g.noteAt - g.start) * fps) : 20, (g.noteAt ? Math.round((g.noteAt - g.start) * fps) : 20) + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}), ...stroke(8)}}>
          {g.note}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};



// ------------------------------------------------------------------ opening title card (kinetic lines on the beat)
const Intro: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, D} = useAnim(g.dur);
  const lines: [string, number][] = g.lines;
  const bgZoom = interpolate(frame, [0, D], [1.15, 1.25]);
  return (
    <AbsoluteFill style={{backgroundColor: C.deep}}>
      {g.bg ? (
        <Img src={staticFile(g.bg)} style={{position: 'absolute', left: -200, top: -100, width: 1480, height: 2120, objectFit: 'cover', transform: `scale(${bgZoom})`, filter: 'blur(34px) brightness(0.5) saturate(1.3)'}} />
      ) : null}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(6,78,59,0.35), rgba(6,40,30,0.9))'}} />
      <div style={{position: 'absolute', left: CX - SAFE_W / 2, width: SAFE_W, top: 960, transform: 'translateY(-50%)', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18}}>
        {lines.map(([text, at], i) => {
          const f = Math.round(at * fps);
          const sp = spring({frame: frame - f, fps, config: {damping: 10, stiffness: 240, mass: 0.6}});
          const last = i === lines.length - 1;
          return (
            <div
              key={i}
              style={{
                fontFamily: ANTON,
                fontSize: last ? 100 : 150,
                lineHeight: 1.05,
                color: last ? C.black : i === 1 ? C.yellow : 'white',
                background: last ? C.yellow : 'transparent',
                padding: last ? '4px 26px' : 0,
                borderRadius: last ? 18 : 0,
                whiteSpace: 'nowrap',
                textAlign: 'center',
                boxShadow: last ? '0 16px 40px rgba(0,0,0,0.5)' : 'none',
                opacity: interpolate(sp, [0, 0.25], [0, 1], {extrapolateRight: 'clamp'}),
                transform: `scale(${interpolate(sp, [0, 1], [1.9, 1])}) rotate(${last ? -2 : 0}deg)`,
                ...(last ? {} : stroke(12)),
              }}
            >
              {text}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ full-frame campaign poster (opening shot)
const Poster: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, D} = useAnim(g.dur);
  const src = staticFile(g.src ?? 'campaign/super_baloi.jpg');
  const inS = spring({frame, fps, config: {damping: 16, stiffness: 120, mass: 0.9}});
  const drift = interpolate(frame, [0, D], [1, 1.035]);
  const flash = interpolate(frame, [0, 5], [0.9, 0], {extrapolateRight: 'clamp'});
  const shine = interpolate(frame, [14, 40], [-60, 160], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const H = (1080 * (g.h ?? 1536)) / (g.w ?? 1024);
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <Img src={src} style={{position: 'absolute', left: -200, top: -100, width: 1480, height: 2120, objectFit: 'cover', filter: 'blur(40px) brightness(0.75) saturate(1.2)'}} />
      <div
        style={{
          position: 'absolute', left: 0, top: (1920 - H) / 2, width: 1080, height: H, overflow: 'hidden',
          transform: `scale(${interpolate(inS, [0, 1], [1.12, 1]) * drift})`, boxShadow: '0 0 80px rgba(0,0,0,0.6)',
        }}
      >
        <Img src={src} style={{width: '100%', height: '100%'}} />
        <div style={{position: 'absolute', top: 0, bottom: 0, left: `${shine}%`, width: '30%', background: 'linear-gradient(100deg, rgba(255,255,255,0), rgba(255,255,255,0.45), rgba(255,255,255,0))', transform: 'skewX(-18deg)'}} />
      </div>
      <AbsoluteFill style={{backgroundColor: 'white', opacity: flash}} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ community photo montage (full-frame, beat cuts, Ken Burns)
const Montage: React.FC<{g: G}> = ({g}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const photos: [string, number, number][] = g.photos; // [src, focusX 0..1, start (s, relative)]
  let idx = 0;
  photos.forEach((p, i) => {
    if (frame >= Math.round(p[2] * fps)) idx = i;
  });
  const [src, fx, st] = photos[idx];
  const f0 = Math.round(st * fps);
  const f1 = idx + 1 < photos.length ? Math.round(photos[idx + 1][2] * fps) : Math.round(g.dur * fps);
  const lf = frame - f0;
  const top = g.top ?? 430;
  const PH = g.ph ?? 1050;
  const PW = PH * 1.5;
  const zoom = interpolate(lf, [0, f1 - f0], [1.0, 1.07]) * interpolate(spring({frame: lf, fps, config: {damping: 14, stiffness: 220, mass: 0.6}}), [0, 1], [1.06, 1]);
  const left = Math.min(0, Math.max(1080 - PW, 540 - fx * PW));
  const flash = interpolate(lf, [0, 4], [idx === 0 ? 0.9 : 0.55, 0], {extrapolateRight: 'clamp'});
  const title = spring({frame: frame - 2, fps, config: {damping: 13, stiffness: 200, mass: 0.6}});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <Img src={staticFile(src)} style={{position: 'absolute', left: -400, top: -60, width: 1880, height: 2040, objectFit: 'cover', filter: 'blur(36px) brightness(0.55) saturate(1.2)'}} />
      <div style={{position: 'absolute', left: 0, top, width: 1080, height: PH, overflow: 'hidden', boxShadow: '0 20px 60px rgba(0,0,0,0.55)', borderTop: `8px solid ${C.yellow}`, borderBottom: `8px solid ${C.yellow}`}}>
        <Img src={staticFile(src)} style={{position: 'absolute', left, top: 0, width: PW, height: PH, transform: `scale(${zoom})`, transformOrigin: `${fx * 100}% 45%`}} />
      </div>
      <div style={{position: 'absolute', left: CX - SAFE_W / 2, width: SAFE_W, top: 250, textAlign: 'center', opacity: title, transform: `translateY(${interpolate(title, [0, 1], [-40, 0])}px)`}}>
        <div style={{fontFamily: ANTON, fontSize: 88, lineHeight: 1.0, color: 'white', letterSpacing: 1, ...stroke(12)}}>{g.title ?? 'BERSAMA MASYARAKAT'}</div>
        <div style={{display: 'inline-block', marginTop: 10, fontFamily: MONT, fontWeight: 900, fontSize: 32, color: C.black, background: C.yellow, padding: '6px 20px', borderRadius: 10}}>{g.sub ?? 'Pasar Tani Seksyen 13, Shah Alam'}</div>
      </div>
      <AbsoluteFill style={{backgroundColor: 'white', opacity: flash}} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ Selangor pioneer -> other states follow
const Rollout: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  const badge = spring({frame, fps, config: {damping: 9, stiffness: 260, mass: 0.6}});
  const line = interpolate(frame, [10, 34], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const n = 4;
  return (
    <Centered y={g.y ?? 1000} style={{opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'center', width: SAFE_W - 40}}>
        <div
          style={{
            position: 'relative',
            background: 'white',
            borderRadius: 24,
            padding: '10px 22px 12px',
            border: `6px solid ${C.yellow}`,
            boxShadow: '0 14px 34px rgba(0,0,0,0.45)',
            transform: `scale(${interpolate(badge, [0, 1], [2.2, 1])}) rotate(-3deg)`,
            opacity: interpolate(badge, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
            textAlign: 'center',
            flexShrink: 0,
          }}
        >
          <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 24, color: 'white', background: C.red, borderRadius: 8, padding: '2px 10px', letterSpacing: 2}}>PERINTIS</div>
          <div style={{fontFamily: ANTON, fontSize: 70, color: C.deep, lineHeight: 1.1}}>{g.lead ?? 'SELANGOR'}</div>
        </div>
        <div style={{flex: 1, position: 'relative', height: 120, marginLeft: 10}}>
          <div style={{position: 'absolute', left: 0, top: 58, height: 8, width: `${line * 100}%`, backgroundImage: `repeating-linear-gradient(90deg, ${C.yellow} 0 18px, transparent 18px 30px)`, borderRadius: 4}} />
          {Array.from({length: n}).map((_, i) => {
            const at = 14 + i * 6;
            const s = spring({frame: frame - at, fps, config: {damping: 9, stiffness: 280, mass: 0.5}});
            return (
              <div key={i} style={{position: 'absolute', left: `${((i + 1) / n) * 100 - 14}%`, top: 4, transform: `scale(${s}) translateY(${interpolate(s, [0, 1], [-40, 0])}px)`}}>
                <Pin size={66} />
              </div>
            );
          })}
        </div>
      </div>
      <div
        style={{
          marginTop: 14,
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: 40,
          color: 'white',
          background: 'rgba(6,78,59,0.92)',
          borderLeft: `10px solid ${C.yellow}`,
          padding: '8px 22px',
          borderRadius: 10,
          opacity: interpolate(frame, [30, 38], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
          transform: `translateY(${interpolate(frame, [30, 38], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}px)`,
          whiteSpace: 'nowrap',
          boxShadow: '0 8px 20px rgba(0,0,0,0.35)',
        }}
      >
        {g.follow ?? 'Diikuti negeri & lokasi lain'}
      </div>
    </Centered>
  );
};

export const Graphic: React.FC<{g: G}> = ({g}) => {
  switch (g.type) {
    case 'headline':
      return <Headline g={g} />;
    case 'bigstat':
      return <BigStat g={g} />;
    case 'location':
      return <Location g={g} />;
    case 'combo':
      return <Combo g={g} />;
    case 'stamp':
      return <Stamp g={g} />;
    case 'price':
      return <Price g={g} />;
    case 'tag':
      return <Tag g={g} />;
    case 'calendar':
      return <Calendar g={g} />;
    case 'sara':
      return <Sara g={g} />;
    case 'checklist':
      return <Checklist g={g} />;
    case 'warning':
      return <Warning g={g} />;
    case 'heat':
      return <Heat g={g} />;
    case 'sticker':
      return <Sticker g={g} />;
    case 'question':
      return <Question g={g} />;
    case 'chapter':
      return <Chapter g={g} />;
    case 'lowerthird':
      return <LowerThird g={g} />;
    case 'campaign':
      return <Campaign g={g} />;
    case 'rollout':
      return <Rollout g={g} />;
    case 'photo':
      return <PhotoFlash g={g} />;
    case 'intro':
      return <Intro g={g} />;
    case 'poster':
      return <Poster g={g} />;
    case 'montage':
      return <Montage g={g} />;
    case 'endcard':
      return <EndCard g={g} />;
    default:
      return null;
  }
};
