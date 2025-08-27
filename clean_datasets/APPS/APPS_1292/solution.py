import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "n, m, p = list(map(int, input().split()))\nspeeds = list(map(int, input().split()))\n\nfield = []\nfor _ in range(n):\n    s = list(input().strip())\n    field.append(s)\n\n\ndef neighbours(i, j):\n    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:\n        if 0 <= i+di < n and 0 <= j+dj < m:\n            yield i+di, j+dj\n\ndef colors():\n    return [str(i) for i in range(1, p+1)]\n\n\nedges = {c:[] for c in colors()}\nfor c in colors():\n    for i in range(n):\n        for j in range(m):\n            if field[i][j] == c:\n                if not all(field[n_i][n_j] == c for (n_i, n_j) in neighbours(i, j)):\n                    edges[c].append((i,j))\n# print(edges)\n\n\ndef up_field(color):\n    edge_color = edges[color]\n\n    new_edge = []\n    for (i,j) in edge_color:\n        for (n_i, n_j) in neighbours(i, j):\n            if field[n_i][n_j] == '.':\n                field[n_i][n_j] = color\n                new_edge.append((n_i, n_j))\n    edges[color] = new_edge\n\n\ndef print_field():\n    for l in field:\n        print(l)\n    print('-'*100)\n\n# print_field()\n\n\nwhile any(len(x) > 0 for x in list(edges.values())):\n    for s, c in zip(speeds, colors()):\n        for i in range(s):\n            up_field(c)\n            if len(edges[c]) == 0:\n                break\n\n    # print_field()\n\n\ncounts = {c:0 for c in colors()}\ncounts['.'] = 0\ncounts['#'] = 0\n\nfor i in range(n):\n    for j in range(m):\n        counts[field[i][j]] += 1\n\nprint(*(counts[c] for c in colors()))\n\n\n\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
