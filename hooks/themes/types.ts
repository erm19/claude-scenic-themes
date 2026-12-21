import type { ThemeSetArgs } from 'claude-code'

export type SceneryName = 'gotham' | 'shire'

export type Scenery = {
  title: string
  alt: string
  svg: string
  colorProblems: string[]
  look: ThemeSetArgs
}
