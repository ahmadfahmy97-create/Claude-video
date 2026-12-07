import React from 'react';
import {Composition} from 'remotion';
import {CLOSING_FRAMES, Edit, Main, Timeline} from './Main';
import timeline from './timeline.json';
import s13 from './s13/timeline.json';

const s13tl = s13 as unknown as Timeline & {music: {src: string; fromSec: number}};

export const RemotionRoot: React.FC = () => (
  <>
    {/* Lawatan FAMA – Pasar Tani Kekal Simpang 4, Perlis */}
    <Composition
      id="Main"
      component={Main}
      durationInFrames={timeline.durationInFrames + CLOSING_FRAMES}
      fps={timeline.fps}
      width={1080}
      height={1920}
    />
    {/* Lawatan Pengerusi FAMA – Pasar Tani Seksyen 13, Shah Alam */}
    <Composition
      id="S13"
      component={Edit}
      durationInFrames={s13tl.durationInFrames + CLOSING_FRAMES}
      fps={s13tl.fps}
      width={1080}
      height={1920}
      defaultProps={{timeline: s13tl, footage: 's13/base.mp4', music: s13tl.music.src, musicFrom: s13tl.music.fromSec}}
    />
  </>
);
