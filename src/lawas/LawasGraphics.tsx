import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {Graphic as SharedGraphic} from '../Graphics';
import {ANTON, C, CX, MONT, SAFE, SAFE_W, stroke} from '../theme';

type G = {type: string; start: number; dur: number; y?: number; [k: string]: any};

const useAnim = (dur: number, out = 8) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const D = Math.round(dur * fps);
  const enter = spring({frame, fps, config: {damping: 14, stiffness: 190, mass: 0.7}});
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

// ------------------------------------------------------------------ lower third (name + role)
const LowerThird: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur, 10);
  const bar = spring({frame, fps, config: {damping: 20, stiffness: 160}});
  const txt = spring({frame: frame - 5, fps, config: {damping: 18, stiffness: 170}});
  const accent = g.accent === 'red' ? C.red : C.green;
  return (
    <div style={{position: 'absolute', left: SAFE.left, top: g.y ?? 1130, transform: 'translateY(-50%)', opacity: exit, maxWidth: SAFE_W}}>
      <div style={{display: 'flex', alignItems: 'stretch', filter: 'drop-shadow(0 10px 22px rgba(0,0,0,0.4))'}}>
        <div style={{width: 16, background: C.yellow, borderRadius: '8px 0 0 8px', transform: `scaleY(${enter})`}} />
        <div
          style={{
            overflow: 'hidden',
            width: interpolate(bar, [0, 1], [0, 1]) * 860,
            maxWidth: 'fit-content',
            background: 'rgba(255,255,255,0.97)',
            borderRadius: '0 14px 14px 0',
          }}
        >
          <div style={{padding: '14px 28px 14px 22px', whiteSpace: 'nowrap', transform: `translateX(${interpolate(txt, [0, 1], [-40, 0])}px)`, opacity: txt}}>
            <div style={{fontFamily: ANTON, fontSize: 56, color: C.black, lineHeight: 1.05, letterSpacing: 0.5}}>{g.name}</div>
            <div style={{display: 'flex', alignItems: 'center', gap: 10, marginTop: 4}}>
              <div style={{width: 12, height: 12, borderRadius: 6, background: accent}} />
              <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 28, color: accent === C.red ? '#B91C1C' : C.deep}}>{g.role}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

// ------------------------------------------------------------------ produce chips that pop on the spoken word
const Chips: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter, exit} = useAnim(g.dur);
  return (
    <Centered y={g.y ?? 430} style={{opacity: exit}}>
      <div
        style={{
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: 36,
          letterSpacing: 2,
          color: C.black,
          background: C.yellow,
          padding: '8px 22px',
          borderRadius: 10,
          transform: `translateY(${interpolate(enter, [0, 1], [-30, 0])}px) rotate(-2deg)`,
          opacity: enter,
          boxShadow: '0 8px 22px rgba(0,0,0,0.35)',
          marginBottom: 16,
        }}
      >
        {g.title}
      </div>
      <div style={{display: 'flex', flexWrap: 'wrap', gap: 14, justifyContent: 'center', maxWidth: 820}}>
        {(g.items as [string, string, number][]).map(([emoji, label, at], i) => {
          const f = Math.round((at - g.start) * fps);
          const s = spring({frame: frame - f, fps, config: {damping: 10, stiffness: 280, mass: 0.5}});
          return (
            <div
              key={i}
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 10,
                background: 'white',
                borderRadius: 999,
                padding: '8px 26px 8px 10px',
                boxShadow: '0 10px 24px rgba(0,0,0,0.35)',
                border: `4px solid ${C.green}`,
                transform: `scale(${s}) rotate(${interpolate(s, [0, 1], [-12, 0])}deg)`,
                opacity: interpolate(s, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
              }}
            >
              <span style={{fontSize: 50, lineHeight: 1}}>{emoji}</span>
              <span style={{fontFamily: MONT, fontWeight: 900, fontSize: 40, color: C.deep}}>{label}</span>
            </div>
          );
        })}
      </div>
    </Centered>
  );
};

// ------------------------------------------------------------------ farmer -> Pasar Tani FAMA -> consumer
const ICONS = ['🧑‍🌾', '🏪', '🛒'];
const Flow: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, exit} = useAnim(g.dur);
  const steps = g.steps as string[];
  const stepGap = Math.round(0.45 * fps);
  return (
    <Centered y={g.y ?? 440} style={{opacity: exit}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 6}}>
        {steps.map((s, i) => {
          const p = spring({frame: frame - i * stepGap, fps, config: {damping: 11, stiffness: 240, mass: 0.6}});
          const a = interpolate(frame - i * stepGap - 6, [0, 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          const mid = i === 1;
          return (
            <React.Fragment key={i}>
              <div
                style={{
                  width: mid ? 300 : 230,
                  padding: '16px 10px 14px',
                  borderRadius: 26,
                  background: mid ? `linear-gradient(160deg, ${C.deep}, ${C.green})` : 'white',
                  border: mid ? `5px solid ${C.yellow}` : `4px solid ${C.green}`,
                  boxShadow: '0 14px 34px rgba(0,0,0,0.45)',
                  textAlign: 'center',
                  transform: `scale(${p}) translateY(${interpolate(p, [0, 1], [40, 0])}px)`,
                  opacity: interpolate(p, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'}),
                }}
              >
                <div style={{fontSize: mid ? 74 : 64, lineHeight: 1.1}}>{ICONS[i]}</div>
                <div style={{fontFamily: ANTON, fontSize: mid ? 44 : 40, lineHeight: 1.05, color: mid ? C.yellow : C.deep, marginTop: 4}}>{s}</div>
              </div>
              {i < steps.length - 1 ? (
                <svg width="46" height="40" viewBox="0 0 46 40" style={{opacity: a, flex: 'none'}}>
                  <path d={`M2 20 H${2 + 30 * a}`} stroke={C.yellow} strokeWidth="9" strokeLinecap="round" />
                  <path d="M28 6 L44 20 L28 34" fill="none" stroke={C.yellow} strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              ) : null}
            </React.Fragment>
          );
        })}
      </div>
      <div
        style={{
          marginTop: 18,
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: 38,
          color: 'white',
          opacity: interpolate(frame, [stepGap * 2 + 6, stepGap * 2 + 14], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
          ...stroke(9),
        }}
      >
        SALURAN PEMASARAN TERUS
      </div>
    </Centered>
  );
};

// ------------------------------------------------------------------ closing card (text marks – swap in official logo files when supplied)
const LogoCard: React.FC<{g: G}> = ({g}) => {
  const {frame, fps, enter} = useAnim(g.dur, 1);
  const marks = ['KPKM', 'FAMA'];
  return (
    <Centered y={g.y ?? 1000}>
      <div
        style={{
          width: SAFE_W - 30,
          background: 'linear-gradient(160deg, rgba(6,78,59,0.96), rgba(22,163,74,0.95))',
          borderRadius: 38,
          padding: '30px 30px 34px',
          boxShadow: '0 22px 60px rgba(0,0,0,0.5)',
          transform: `translateY(${interpolate(enter, [0, 1], [320, 0])}px)`,
          opacity: enter,
          textAlign: 'center',
          border: '4px solid rgba(255,255,255,0.75)',
        }}
      >
        <div style={{fontFamily: MONT, fontWeight: 900, fontSize: 34, color: C.yellow, letterSpacing: 2}}>JELAJAH SEMARAK TANI • SARAWAK</div>
        <div style={{display: 'flex', justifyContent: 'center', gap: 26, margin: '22px 0 18px'}}>
          {marks.map((m, i) => {
            const s = spring({frame: frame - 6 - i * 5, fps, config: {damping: 10, stiffness: 240}});
            return (
              <div
                key={m}
                style={{
                  width: 250,
                  height: 130,
                  borderRadius: 24,
                  background: 'white',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontFamily: ANTON,
                  fontSize: 82,
                  color: C.deep,
                  letterSpacing: 2,
                  boxShadow: '0 10px 24px rgba(0,0,0,0.3)',
                  transform: `scale(${s})`,
                }}
              >
                {m}
              </div>
            );
          })}
        </div>
        <div style={{fontFamily: ANTON, fontSize: 66, color: 'white', lineHeight: 1.05}}>MALAYSIA MADANI</div>
        <div
          style={{
            display: 'inline-block',
            marginTop: 18,
            background: C.yellow,
            color: C.black,
            fontFamily: MONT,
            fontWeight: 900,
            fontSize: 34,
            padding: '12px 28px',
            borderRadius: 999,
            transform: `scale(${spring({frame: frame - 16, fps, config: {damping: 11, stiffness: 200}})})`,
          }}
        >
          #JelajahSemarakTani #PasarTaniFAMA
        </div>
      </div>
    </Centered>
  );
};

export const LawasGraphic: React.FC<{g: G}> = ({g}) => {
  switch (g.type) {
    case 'lowerthird':
      return <LowerThird g={g} />;
    case 'chips':
      return <Chips g={g} />;
    case 'flow':
      return <Flow g={g} />;
    case 'logocard':
      return <LogoCard g={g} />;
    default:
      return <SharedGraphic g={g as any} />;
  }
};
