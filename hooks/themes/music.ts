import type { ThemeSound } from 'claude-code'

type AmbienceLayers = NonNullable<ThemeSound['ambience']>['layers']

export const SHIRE_MUSIC: AmbienceLayers = [
  { wave: 'triangle', notes: ['G2', 'D3'], drone: true, gain: 0.05, filter: { type: 'lowpass', hz: 420 }, tremolo: { hz: 0.08, depth: 0.5 } },
  { wave: 'triangle', notes: ['G4', 'B4', 'D5', 'E5', 'D5', 'B4'], step: 0.44, scatter: 0.05, gain: 0.14, pan: -0.15, attack: 0.008, release: 1.1 },
  { wave: 'triangle', notes: ['E4', 'G4', 'A4', 'B4', 'A4', 'G4'], step: 0.44, scatter: 0.04, gain: 0.12, pan: 0.2, attack: 0.008, release: 1.1 },
]

export const GOTHAM_MUSIC: AmbienceLayers = [
  { wave: 'saw', notes: ['D2', 'A2'], drone: true, gain: 0.08, filter: { type: 'lowpass', hz: 180, to: 360 }, tremolo: { hz: 0.06, depth: 0.4 } },
  { wave: 'triangle', notes: ['D3', 'F3', 'A3', 'C4'], scatter: 0.16, gain: 0.13, attack: 1.4, release: 2.5, filter: { type: 'lowpass', hz: 900 } },
  { wave: 'sine', notes: ['A4', 'F4', 'E4', 'D4'], step: 0.75, scatter: 0.035, gain: 0.1, pan: 0.25, attack: 0.06, release: 1.6 },
]

export const WIZARD_MUSIC: AmbienceLayers = [
  { wave: 'sine', notes: ['E3', 'B3'], drone: true, gain: 0.06, tremolo: { hz: 0.07, depth: 0.5 } },
  { wave: 'bell', notes: ['E5', 'G#5', 'B5', 'A#5', 'F#5'], step: 0.5, scatter: 0.05, gain: 0.1, pan: -0.25, attack: 0.004, release: 1.4 },
  { wave: 'bell', notes: ['B4', 'E5', 'D#5', 'G#4'], step: 0.75, scatter: 0.04, gain: 0.08, pan: 0.25, attack: 0.004, release: 1.5 },
]
