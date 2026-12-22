import type { Register } from 'claude-code'

import { isSceneryName, nextSceneryName, readSceneryName, SCENERIES, showScenery, switchScenery } from './scenery'
import { chooseSwitch, isSoundPartOn, setSoundPart } from './sound'

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'scenery',
      description: "Switch theme: the Shire, Gotham Nights or the Wizard's Corridor",
      argumentHint: '[shire|gotham|wizard]',
      immediate: true,
    })
    await $.command.register({
      name: 'scenery-music',
      description: "Turn the theme's music on or off",
      argumentHint: '[on|off]',
      immediate: true,
    })
    await $.command.register({
      name: 'scenery-sounds',
      description: "Turn the theme's ambient sounds on or off",
      argumentHint: '[on|off]',
      immediate: true,
    })
    await showScenery($, await readSceneryName($))

    return next(e)
  })

  on('command.run', { command: 'scenery' }, async ($, { args }) => {
    const requestedName = args.trim().toLowerCase()

    if (requestedName !== '' && !isSceneryName(requestedName)) {
      return { text: `No theme called "${requestedName}". Try /scenery shire, /scenery gotham or /scenery wizard.` }
    }

    const chosenName = requestedName === '' ? nextSceneryName(await readSceneryName($)) : requestedName
    await switchScenery($, chosenName)

    return { text: `Theme: ${SCENERIES[chosenName].title}` }
  })

  on('command.run', { command: 'scenery-music' }, async ($, { args }) => {
    const isOn = chooseSwitch(args, await isSoundPartOn($, 'music'))

    if (isOn === undefined) {
      return { text: 'Use /scenery-music on or /scenery-music off.' }
    }

    await setSoundPart($, 'music', isOn)
    await showScenery($, await readSceneryName($))

    return { text: `Music: ${isOn ? 'on' : 'off'}` }
  })

  on('command.run', { command: 'scenery-sounds' }, async ($, { args }) => {
    const isOn = chooseSwitch(args, await isSoundPartOn($, 'sounds'))

    if (isOn === undefined) {
      return { text: 'Use /scenery-sounds on or /scenery-sounds off.' }
    }

    await setSoundPart($, 'sounds', isOn)
    await showScenery($, await readSceneryName($))

    return { text: `Ambient sounds: ${isOn ? 'on' : 'off'}` }
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }

    const { scene } = e.props

    if (!isSceneryName(scene)) {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)
    const { svg, alt } = SCENERIES[scene]

    return <Svg source={svg} alt={alt} isInteractive />
  })
}
