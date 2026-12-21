import type { Register } from 'claude-code'

import { isSceneryName, readSceneryName, SCENERIES, showScenery, switchScenery } from './scenery'

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'scenery',
      description: 'Switch between the Shire and Gotham Nights themes',
      argumentHint: '[shire|gotham]',
      immediate: true,
    })
    await showScenery($, await readSceneryName($))

    return next(e)
  })

  on('command.run', { command: 'scenery' }, async ($, { args }) => {
    const requestedName = args.trim().toLowerCase()

    if (requestedName !== '' && !isSceneryName(requestedName)) {
      return { text: `No theme called "${requestedName}". Try /scenery shire or /scenery gotham.` }
    }

    const otherName = (await readSceneryName($)) === 'shire' ? 'gotham' : 'shire'
    const chosenName = requestedName === '' ? otherName : requestedName
    await switchScenery($, chosenName)

    return { text: `Theme: ${SCENERIES[chosenName].title}` }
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
