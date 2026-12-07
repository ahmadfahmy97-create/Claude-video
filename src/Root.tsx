import React from 'react';
import {Composition} from 'remotion';
import {CLOSING_FRAMES, Main} from './Main';
import timeline from './timeline.json';
import {LAWAS_FRAMES, LawasMain} from './lawas/LawasMain';
import lawas from './lawas/timeline.json';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="Lawas"
      component={LawasMain}
      durationInFrames={LAWAS_FRAMES}
      fps={lawas.fps}
      width={1080}
      height={1920}
      defaultProps={{draftLabel: true}}
    />
    <Composition
      id="Main"
      component={Main}
      durationInFrames={timeline.durationInFrames + CLOSING_FRAMES}
      fps={timeline.fps}
      width={1080}
      height={1920}
    />
  </>
);
