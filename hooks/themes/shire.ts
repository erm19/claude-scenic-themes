import type { ThemeColors, ThemeSound } from 'claude-code'

import { makeColors } from '../make-colors.js'
import { SHIRE_SCENE } from '../scenes/shire'
import { SHIRE_MUSIC } from './music'
import type { Scenery } from './types'

const { theme, problems } = makeColors({
  label: 'The Shire',
  roles: { accent: '#4b7a2b', danger: '#b5402f', success: '#2c8a62', warning: '#b27a16', pro: '#7a5a9a' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#e9e6cc',
        'surface-1': '#f1eed9',
        'surface-2': '#f8f5e6',
        'text-primary': '#20280f',
        'text-secondary': '#303920',
        'text-muted': '#3a4326',
      },
    },
  },
  dark: {
    roles: { accent: '#8bbf4f' },
    gray: {
      anchors: {
        'surface-0': '#122019',
        'surface-1': '#18281f',
        'surface-2': '#1e3026',
        'surface-3': '#23362b',
        'text-primary': '#f4eeda',
        'text-secondary': '#dcd8c0',
        'text-muted': '#bfc0a8',
      },
    },
  },
})

const colors: ThemeColors = {
  ...theme,
  inputs: {
    light: { ...theme.inputs.light, 'bg-user-message': '#d5e3b0', 'text-user-message': '#20280f' },
    dark: { ...theme.inputs.dark, 'bg-user-message': '#3a5428', 'text-user-message': '#f7f2df' },
  },
}

const BIRDSONG: ThemeSound = {
  ambience: {
    reverb: 0.25,
    layers: [
      ...SHIRE_MUSIC,
      { wave: 'pink', drone: true, gain: 0.07, filter: { type: 'lowpass', hz: 350, to: 800 } },
      {
        wave: 'sine',
        notes: [2350, 2800, 2500, 3150, 2700],
        step: 0.16,
        glide: 3,
        scatter: 0.12,
        gain: 0.22,
        pan: -0.5,
        attack: 0.02,
        release: 0.14,
      },
      {
        wave: 'sine',
        notes: [4100, 4100, 4500, 4100],
        step: 0.1,
        glide: -4,
        scatter: 0.1,
        gain: 0.12,
        pan: 0.6,
        attack: 0.01,
        release: 0.08,
      },
      {
        wave: 'sine',
        notes: [3300, 3600, 3900],
        scatter: 0.08,
        gain: 0.12,
        pan: 0.2,
        attack: 0.08,
        release: 0.7,
        tremolo: { hz: 17, depth: 0.9 },
      },
      { wave: 'sine', notes: ['E5', 'C5'], step: 0.42, scatter: 0.03, gain: 0.1, pan: -0.8, attack: 0.03, release: 0.32 },
    ],
  },
}

export const SHIRE: Scenery = {
  title: 'The Shire',
  alt: 'Pixel art of a hillside home with a round door, a great tree and a stream',
  svg: SHIRE_SCENE,
  colorProblems: problems,
  look: {
    colors,
    backdrop: { scene: 'shire', glass: { blur: 1, opacity: 0.62 } },
    sound: BIRDSONG,
    style: {
      Heading: { fontFamily: ['serif'], fontWeight: 'semibold' },
      UserMessage: { color: 'text-user-message', backgroundColor: 'bg-user-message', radius: 18, paddingX: 16, paddingY: 10 },
    },
  },
}
