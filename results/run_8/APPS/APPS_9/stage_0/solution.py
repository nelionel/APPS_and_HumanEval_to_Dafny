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
        _SRC = "#!/usr/bin/env python3\n\n\nd = int(input().strip())\n[n, m] = list(map(int, input().strip().split()))\nHxds = [0 for _ in range(n)]\nHyds = [0 for _ in range(m)]\nVxds = [0 for _ in range(n)]\nVyds = [0 for _ in range(m)]\nds = []\nfor i in range(d):\n\tx1, y1, x2, y2 = list(map(int, input().strip().split()))\n\tif x1 == x2:\n\t\tHxds[x1 - 1] += 1\n\t\tHyds[min(y1, y2) - 1] += 1\n\t\tds.append((x1 - 1, min(y1, y2) - 1, 'h'))\n\telse:\n\t\tVxds[min(x1, x2) - 1] += 1\n\t\tVyds[y1 - 1] += 1\n\t\tds.append((min(x1, x2) - 1, y1 - 1, 'v'))\ncl, cr, ct, cb = list(map(int, input().strip().split()))\n\nif (d - 1 - cl - cr) * (d - 1 - ct - cb) > 0:\n\tprint(-1)\n\treturn\n\n\ndef makeI(xs):\n\tI = [0 for _ in range(len(xs) + 1)]\n\tfor i in range(len(xs)):\n\t\tI[i + 1] = I[i] + xs[i]\n\treturn I\n\ndef find_x_Hor(IH, IV, l, cl, cr):\n\tif cl + cr > d - 1:\n\t\treturn -1\n\tx = 0\n\twhile x <= l and (IH[x] + IV[x] < cl or d - IH[x + 1] - IV[x] > cr):\n\t\tx += 1\n\tif x < l and IH[x] + IV[x] == cl and (d - IH[x + 1] - IV[x]) == cr:\n\t\treturn x\n\treturn -1\n\ndef find_x_Vert(IH, IV, l, cl, cr):\n\tif cl + cr < d - 1:\n\t\treturn -1\n\tx = 0\n\twhile x < l and (IH[x + 1] + IV[x + 1] < cl + 1 or d - IH[x + 1] - IV[x] > cr + 1):\n\t\tx += 1\n\tif x < l and IH[x + 1] + IV[x + 1] == cl + 1 and (d - IH[x + 1] - IV[x]) == cr + 1:\n\t\treturn x\n\treturn -1\n\t\n\nIHx = makeI(Hxds)\nIHy = makeI(Hyds)\nIVx = makeI(Vxds)\nIVy = makeI(Vyds)\n\nif ct + cb >= d - 1 and cr + cl <= d - 1:  # horizontal sofa\n\tx = find_x_Hor(IHx, IVx, n, cl, cr)\n\ty = find_x_Vert(IVy, IHy, m, ct, cb)\n\tif x >= 0 and y >= 0:\n\t\tif (x, y, 'h') in ds:\n\t\t\tprint(ds.index((x, y, 'h')) + 1)\n\t\t\treturn\n\nif ct + cb <= d - 1 and cr + cl >= d - 1:  # vertical sofa\n\tx = find_x_Vert(IHx, IVx, n, cl, cr)\n\ty = find_x_Hor(IVy, IHy, m, ct, cb)\n\tif x >= 0 and y >= 0:\n\t\tif (x, y, 'v') in ds:\n\t\t\tprint(ds.index((x, y, 'v')) + 1)\n\t\t\treturn\n\nprint(-1)\n\n"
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
