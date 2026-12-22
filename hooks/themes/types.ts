import type { ThemeSetArgs, ThemeSound } from 'claude-code'

export type SceneryName = 'shire' | 'gotham' | 'wizard'

export type AmbienceLayers = NonNullable<ThemeSound['ambience']>['layers']

export type Scenery = {
  title: string
  alt: string
  svg: string
  colorProblems: string[]
  music: AmbienceLayers
  sounds: AmbienceLayers
  reverb: number
  look: Omit<ThemeSetArgs, 'sound'>
}
