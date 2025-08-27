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
        _SRC = "n, A, C = list(map(int, input().split()))\n\ndef Ro(x, y):\n    return A * x - y + C\n \nhuh = []\n \nfor i in range(n):\n    z, x, y = list(map(int, input().split()))\n    huh.append((Ro(x + z, z * A + y), x))\nhuh = sorted(huh)\nanss = 0\nc1 = 0\nc2 = 0\nprev = (-9999999999999, -999999999999999)\ng = []\n\nhuh.append((-9999999999999, -999999999999999))\n#print(huh)\nfor huhh in huh:\n    if huhh[0] != prev[0]:\n        g.append(c1)\n        #print(g)\n        for j in g:\n            anss += (c2 - j) * j\n        g = []\n        c1 = 1\n        c2 = 1\n        prev = (huhh[0], huhh[1])\n        continue\n    c2 += 1\n    if huhh[1] != prev[1]:\n        g.append(c1)\n        c1 = 0\n        prev = (huhh[0], huhh[1])\n    c1 += 1\nprint(anss)\n"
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
