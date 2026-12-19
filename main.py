import os


def solve(rows):
    h = len(rows)
    w = max(len(r) for r in rows)
    grid = b''.join(r.ljust(w, b'#') for r in rows)
    start = grid.find(83)
    goal = grid.find(69)
    if start < 0 or goal < 0:
        return -1
    seen = bytearray(h * w)
    wall = 35
    seen[start] = 1
    frontier = [start]
    dist = 0
    while frontier:
        nxt = []
        append = nxt.append
        for cell in frontier:
            if cell == goal:
                return dist
            r, c = divmod(cell, w)
            if c > 0:
                nb = cell - 1
                if not seen[nb] and grid[nb] != 35:
                    seen[nb] = 1
                    append(nb)
            if c + 1 < w:
                nb = cell + 1
                if not seen[nb] and grid[nb] != 35:
                    seen[nb] = 1
                    append(nb)
            if r > 0:
                nb = cell - w
                if not seen[nb] and grid[nb] != 35:
                    seen[nb] = 1
                    append(nb)
            if r + 1 < h:
                nb = cell + w
                if not seen[nb] and grid[nb] != 35:
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
        dist += 1
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(f for f in os.listdir(in_dir) if f.endswith('.in'))
    with open(os.path.join(in_dir, name), 'rb') as fh:
        text = fh.read().replace(b'\r\n', b'\n').strip(b'\n')
    answers = []
    if text.strip():
        for block in text.split(b'\n\n'):
            rows = [r for r in block.split(b'\n') if r != b'']
            if rows:
                answers.append(str(solve(rows)))
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as fh:
        fh.write('\n'.join(answers) + ('\n' if answers else ''))


main()
