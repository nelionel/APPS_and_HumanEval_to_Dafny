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
        _SRC = "from collections import defaultdict\nimport bisect\n\nn = int(input())\nx0, y0 = list(map(int, input().split(' ')))\nverticale = []\nhorizontale = []\ndiagonale1 = []\ndiagonale2 = []\nfor _ in range(n):\n    t, x, y = input().split(' ')\n    x, y = int(x), int(y)\n    if x == x0:\n        verticale.append((y, t))\n    if y == y0:\n        horizontale.append((x, t))\n    if x+y == x0+y0:\n        diagonale1.append((x, t))\n    if x-y == x0-y0:\n        diagonale2.append((x, t))\n\ndead = False\nv = sorted(verticale)\nif v:\n    l = bisect.bisect(v, (y0, 'K'))\n    if 0 < l < len(v):\n        if v[l][1] in {'Q', 'R'} or v[l-1][1] in {'Q', 'R'}:\n            dead = True\n    elif l == 0:\n        if v[0][1] in {'Q', 'R'}:\n            dead = True\n    else:\n        if v[len(v)-1][1] in {'Q', 'R'}:\n            dead = True\nv = sorted(horizontale)\nif v:\n    l = bisect.bisect(v, (x0, 'K'))\n    if 0 < l < len(v):\n        if v[l][1] in {'Q', 'R'} or v[l-1][1] in {'Q', 'R'}:\n            dead = True\n    elif l == 0:\n        if v[0][1] in {'Q', 'R'}:\n            dead = True\n    else:\n        if v[len(v)-1][1] in {'Q', 'R'}:\n            dead = True\nv = sorted(diagonale1)\nif v:\n    l = bisect.bisect(v, (x0, 'K'))\n    if 0 < l < len(v):\n        if v[l][1] in {'Q', 'B'} or v[l-1][1] in {'Q', 'B'}:\n            dead = True\n    elif l == 0:\n        if v[0][1] in {'Q', 'B'}:\n            dead = True\n    else:\n        if v[len(v)-1][1] in {'Q', 'B'}:\n            dead = True\nv = sorted(diagonale2)\nif v:\n    l = bisect.bisect(v, (x0, 'K'))\n    if 0 < l < len(v):\n        if v[l][1] in {'Q', 'B'} or v[l-1][1] in {'Q', 'B'}:\n            dead = True\n    elif l == 0:\n        if v[0][1] in {'Q', 'B'}:\n            dead = True\n    else:\n        if v[len(v)-1][1] in {'Q', 'B'}:\n            dead = True\nif dead:\n    print('YES')\nelse:\n    print('NO')\n"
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
