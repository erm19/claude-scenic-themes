# Claude scenic themes

Two animated themes with ambient sound for the Claude desktop and mobile apps. The terminal and editor extensions don't draw themes.

- **The Shire**: a pixel-art hillside home with a round door, a great tree and a stream. It follows light and dark mode: sun and clouds by day, stars, lanterns and fireflies by night. Sound: birdsong.
- **Gotham Nights**: an Art Deco city under a crimson sky, with searchlights and airships. Always dark. Sound: bats flying past now and then.

Sound plays only in the desktop app, once you press the speaker in the session's title bar.

## Install

In a terminal session:

```
/plugin install scenic-themes --marketplace erm19/claude-scenic-themes
```

From a shell:

```bash
claude plugin install scenic-themes --marketplace erm19/claude-scenic-themes
```

The repository is private, so the computer you install from needs GitHub access to it.

## Switch themes

- `/scenery` switches to the other theme
- `/scenery shire` or `/scenery gotham` picks one

Your choice is remembered.

## Change the art

The scenes in `hooks/scenes/` are generated. Edit the scripts in `art/`, then rebuild (needs Python 3 and numpy):

```bash
python3 art/build.py
```

`hooks/make-colors.js` and `hooks/make-colors.d.ts` are copied from Claude Code's plugin-authoring skill. Leave them as they are.
