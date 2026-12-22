import type { ThemeSound } from 'claude-code'

import { makeColors } from '../make-colors.js'
import { GOTHAM_SCENE } from '../scenes/gotham'
import { GOTHAM_MUSIC } from './music'
import type { Scenery } from './types'

const { theme, problems } = makeColors({
  label: 'Gotham Nights',
  only: 'dark',
  roles: { accent: '#f2b418', danger: '#e5383b', success: '#3fb58f', warning: '#e0762a', pro: '#8f7bf0' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#30090e',
        'surface-1': '#390c12',
        'surface-2': '#410f16',
        'surface-3': '#471219',
        'text-primary': '#f5eee2',
        'text-secondary': '#e0d4c8',
        'text-muted': '#c4b4a8',
      },
    },
  },
})

const PASSING_BATS: ThemeSound = {
  ambience: {
    reverb: 0.3,
    layers: [
      ...GOTHAM_MUSIC,
      {
        wave: 'pink',
        scatter: 0.035,
        gain: 0.5,
        pan: -0.6,
        attack: 0.5,
        release: 1.8,
        filter: { type: 'bandpass', hz: 420, to: 900 },
        tremolo: { hz: 11, depth: 1 },
      },
      {
        wave: 'pink',
        scatter: 0.03,
        gain: 0.38,
        pan: 0.6,
        attack: 0.35,
        release: 1.4,
        filter: { type: 'bandpass', hz: 800, to: 380 },
        tremolo: { hz: 13, depth: 1 },
      },
      {
        wave: 'sine',
        notes: [6200, 6900, 6500],
        step: 0.07,
        glide: -5,
        scatter: 0.025,
        gain: 0.05,
        pan: 0.3,
        attack: 0.004,
        release: 0.05,
      },
    ],
  },
}

export const GOTHAM: Scenery = {
  title: 'Gotham Nights',
  alt: 'An Art Deco city at night under a crimson sky',
  svg: GOTHAM_SCENE,
  colorProblems: problems,
  look: {
    colors: theme,
    overrideColorScheme: 'dark',
    backdrop: { scene: 'gotham', glass: { blur: 1, tint: '#1a080a', opacity: 0.4 } },
    sound: PASSING_BATS,
    style: {
      Heading: { color: '#f7c65a', fontWeight: 'semibold', letterSpacing: 1 },
      UserMessage: {
        color: '#fbf3e6',
        backgroundColor: '#6b1217',
        borderColor: '#c98a2b',
        radius: 6,
        paddingX: 16,
        paddingY: 10,
      },
      AssistantMessage: { color: '#f5eee2', backgroundColor: '#140a0bc0', radius: 6, paddingX: 16, paddingY: 12 },
      ToolUse: { color: '#d6c8bb', backgroundColor: '#1c0f10c0', radius: 4, paddingX: 8 },
    },
  },
}
