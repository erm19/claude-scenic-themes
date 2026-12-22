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
