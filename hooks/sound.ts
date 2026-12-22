import type { EngineInterface, ThemeSound } from 'claude-code'

import type { Scenery } from './themes/types'

type SoundPart = 'music' | 'sounds'

export async function isSoundPartOn($: EngineInterface, part: SoundPart): Promise<boolean> {
  return (await $.store.get(part)) !== 'off'
}

export async function setSoundPart($: EngineInterface, part: SoundPart, isOn: boolean): Promise<void> {
  await $.store.set(part, isOn ? 'on' : 'off')
}

export async function readSound($: EngineInterface, { music, sounds, reverb }: Scenery): Promise<ThemeSound> {
  const layers = [
    ...((await isSoundPartOn($, 'music')) ? music : []),
    ...((await isSoundPartOn($, 'sounds')) ? sounds : []),
  ]

  return layers.length === 0 ? {} : { ambience: { reverb, layers } }
}

export const chooseSwitch = (args: string, isOnNow: boolean): boolean | undefined => {
  const request = args.trim().toLowerCase()

  if (request === '') {
    return !isOnNow
  }

  return request === 'on' ? true : request === 'off' ? false : undefined
}
