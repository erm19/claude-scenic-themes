import { expect, mock, test } from 'claude-code/testing'

import { SCENERIES } from './scenery'

test('Desktop will paint every color', () => {
  for (const { colorProblems } of Object.values(SCENERIES)) {
    expect(colorProblems.filter(line => line.startsWith("Desktop won't paint"))).toEqual([])
  }
})

test('/scenery switches, remembers and rejects unknown names', async ($, on) => {
  const scenes: unknown[] = []
  mock.store(on)
  on('command.register', () => ({ value: { command: 'scenery' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('theme.set', (_, { backdrop }) => {
    scenes.push(backdrop && 'scene' in backdrop ? backdrop.scene : undefined)

    return { value: { isDrawn: true, requestId: 'backdrop' } }
  })

  const start = () => $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  const runScenery = (args: string) =>
    $.command.run({ command: 'scenery', args, origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 80 } })
  await start()
  await runScenery('')
  await start()
  await runScenery('')
  await runScenery('')
  const refused = await runScenery('mordor')

  expect(scenes).toEqual(['shire', 'gotham', 'gotham', 'wizard', 'shire'])
  expect(refused.text).toMatch(/No theme called "mordor"/)
})

test('music and ambient sounds switch off separately and stay off', async ($, on) => {
  const { music, sounds } = SCENERIES.shire
  const layerCounts: number[] = []
  mock.store(on)
  on('command.register', () => ({ value: { command: 'scenery' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('theme.set', (_, { sound }) => {
    layerCounts.push(sound?.ambience?.layers.length ?? 0)

    return { value: { isDrawn: true, requestId: 'backdrop' } }
  })

  const run = (command: string, args: string) =>
    $.command.run({ command, args, origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 80 } })
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await run('scenery-music', 'off')
  await run('scenery-sounds', '')
  await run('scenery', 'shire')
  await run('scenery-music', 'on')
  const refused = await run('scenery-music', 'louder')

  expect(layerCounts).toEqual([music.length + sounds.length, sounds.length, 0, 0, music.length])
  expect(refused.text).toMatch(/scenery-music on/)
})

test('every scene draws on desktop and mobile', async $ => {
  for (const surface of ['desktop', 'mobile'] as const) {
    for (const scene of Object.keys(SCENERIES)) {
      const ui = await $.ui.mount({
        plugin: 'scenic-themes',
        component: 'Backdrop',
        surface,
        props: { scene, plugin: 'scenic-themes', glass: false },
      })
      expect(await ui.find({ type: 'Svg' })).toBeDefined()
      await ui.unmount()
    }
  }
})
