import type { ThemeSound } from 'claude-code'

import { makeColors } from '../make-colors.js'
import { WIZARD_SCENE } from '../scenes/wizard'
import { WIZARD_MUSIC } from './music'
import type { Scenery } from './types'

const { theme, problems } = makeColors({
  label: "Wizard's Corridor",
  only: 'dark',
  roles: { accent: '#d98a4e', danger: '#e2555a', success: '#4fb8a0', warning: '#e0a93c', pro: '#a67cf2' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#1c1128',
        'surface-1': '#241631',
        'surface-2': '#2c1b3b',
        'surface-3': '#322042',
        'text-primary': '#f6ecdf',
        'text-secondary': '#e0d2d3',
        'text-muted': '#c5b3c0',
      },
    },
  },
})

const TORCHES_AND_CHIMES: ThemeSound = {
  ambience: {
    reverb: 0.45,
    layers: [
      ...WIZARD_MUSIC,
      { wave: 'crackle', drone: true, gain: 0.12, filter: { type: 'lowpass', hz: 2400 } },
      { wave: 'brown', drone: true, gain: 0.1, filter: { type: 'lowpass', hz: 180, to: 380 } },
      {
        wave: 'bell',
        notes: ['E5', 'B5', 'F#6', 'G#6'],
        step: 0.22,
        scatter: 0.025,
        gain: 0.09,
        pan: 0.4,
        attack: 0.02,
        release: 1.6,
      },
      {
        wave: 'sine',
        notes: [190, 240, 210],
        scatter: 0.12,
        glide: 9,
        gain: 0.1,
        pan: 0.5,
        attack: 0.01,
        release: 0.12,
      },
    ],
  },
}

export const WIZARD: Scenery = {
  title: "Wizard's Corridor",
  alt: 'Pixel art of a torchlit stone corridor with plum banners, floating candles, a spellbook and a cauldron',
  svg: WIZARD_SCENE,
  colorProblems: problems,
  look: {
    colors: theme,
    overrideColorScheme: 'dark',
    backdrop: { scene: 'wizard', glass: { blur: 1, tint: '#150b20', opacity: 0.45 } },
    sound: TORCHES_AND_CHIMES,
    style: {
      Heading: { color: '#f0b56b', fontFamily: ['serif'], fontWeight: 'semibold' },
      UserMessage: {
        color: '#fbf1e4',
        backgroundColor: '#54265a',
        borderColor: '#bd7843',
        radius: 8,
        paddingX: 16,
        paddingY: 10,
      },
      AssistantMessage: { color: '#f6ecdf', backgroundColor: '#150b20c0', radius: 8, paddingX: 16, paddingY: 12 },
      ToolUse: { color: '#e0d2d3', backgroundColor: '#1c1128c0', radius: 6, paddingX: 8 },
    },
  },
}
