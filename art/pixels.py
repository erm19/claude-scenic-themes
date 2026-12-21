import numpy as np

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


class Canvas:
    def __init__(self, width, height, names, seed):
        self.width, self.height, self.names = width, height, list(names)
        self.cells = np.full((height, width), -1)
        self.y, self.x = np.mgrid[0:height, 0:width]
        self.bayer = np.tile(BAYER, (height // 4 + 1, width // 4 + 1))[:height, :width]
        self.rng = np.random.default_rng(seed)

    def paint(self, mask, name):
        self.cells[mask] = self.names.index(name)

    def ramp(self, mask, level, names, dither=.5):
        steps = np.clip(np.floor(level * len(names) + (self.bayer - .5) * dither), 0, len(names) - 1).astype(int)
        for step, name in enumerate(names):
            self.paint(mask & (steps == step), name)

    def noise(self, scale):
        rows, cols = self.height // scale + 3, self.width // scale + 3
        grid = self.rng.random((rows, cols))
        gy, gx = self.y / scale, self.x / scale
        iy, ix = gy.astype(int), gx.astype(int)
        fy, fx = gy - iy, gx - ix
        return ((grid[iy, ix] * (1 - fx) + grid[iy, ix + 1] * fx) * (1 - fy)
                + (grid[iy + 1, ix] * (1 - fx) + grid[iy + 1, ix + 1] * fx) * fy)

    def disc(self, cx, cy, rx, ry=None):
        return ((self.x - cx) / rx) ** 2 + ((self.y - cy) / (ry or rx)) ** 2 <= 1

    def box(self, x, y, width, height):
        return (self.x >= x) & (self.x < x + width) & (self.y >= y) & (self.y < y + height)

    def dot(self, x, y, name):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.cells[int(y), int(x)] = self.names.index(name)

    def tiles(self, prefix):
        return ''.join(f'<path class="{prefix}{index}" d="{path}"/>' for index in range(len(self.names)) if (path := self._path(index)))

    def _path(self, index):
        # A run may cover cells a later color paints over, so dithered areas need far fewer runs.
        paintable, own = self.cells >= index, self.cells == index
        commands = []
        for row in range(self.height):
            column, cursor = 0, None
            while column < self.width:
                if not own[row, column]:
                    column += 1
                    continue
                end = last = column
                while end < self.width and paintable[row, end]:
                    if own[row, end]:
                        last = end
                    end += 1
                commands.append(f'M{column} {row}.5' if cursor is None else f'm{column - cursor} 0')
                commands.append(f'h{last + 1 - column}')
                cursor = column = last + 1
        return ''.join(commands)


def palette_css(prefix, shades, mode):
    return ''.join(f'.{prefix}{index}{{stroke:{pair[mode]}}}' for index, pair in enumerate(shades))
