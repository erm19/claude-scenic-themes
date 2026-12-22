import type { EngineInterface, ThemeSetArgs, ThemeSound } from 'claude-code'

import { readSound } from './sound'
import { GOTHAM } from './themes/gotham'
import { SHIRE } from './themes/shire'
import type { Scenery, SceneryName } from './themes/types'
import { WIZARD } from './themes/wizard'

export const SCENERIES: Record<SceneryName, Scenery> = { shire: SHIRE, gotham: GOTHAM, wizard: WIZARD }

const ROTATION: readonly SceneryName[] = ['shire', 'gotham', 'wizard']

const DEFAULT_SCENERY: SceneryName = 'shire'
const STORE_KEY = 'scenery'

export const isSceneryName = (value: unknown): value is SceneryName => ROTATION.some(name => name === value)

export const nextSceneryName = (name: SceneryName): SceneryName =>
  ROTATION[(ROTATION.indexOf(name) + 1) % ROTATION.length] ?? DEFAULT_SCENERY

export async function readSceneryName($: EngineInterface): Promise<SceneryName> {
  const storedName = await $.store.get(STORE_KEY)

  return isSceneryName(storedName) ? storedName : DEFAULT_SCENERY
}

// Older app builds refuse a whole theme that names `sound` or `style`.
const supportedVariants = ({ style, ...base }: Scenery['look'], sound: ThemeSound): ThemeSetArgs[] => [
  { ...base, ...(sound.ambience && { sound }), style },
  { ...base, style },
  base,
]

export async function showScenery($: EngineInterface, name: SceneryName): Promise<void> {
  const sound = await readSound($, SCENERIES[name])
  let refusal: unknown

  for (const variant of supportedVariants(SCENERIES[name].look, sound)) {
    try {
      await $.theme.set(variant)
      return
    } catch (error) {
      refusal = error
      $.ui.log(String(error))
    }
  }

  throw refusal
}

export async function switchScenery($: EngineInterface, name: SceneryName): Promise<void> {
  await showScenery($, name)
  await $.store.set(STORE_KEY, name)
}
