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
        _SRC = "from collections import*\nn, m, k = map(int, input().split())\nb = [[int(v) for v in input().split()] for _ in range(n)]\nif m < n:\n    a = [[b[j][i] for j in range(n)] for i in range(m)]\n    b = a\n    m, n = n, m\ncntrs = [Counter() for _ in range(n)]\nd = (n + m-1) // 2\nfor i in range(1<<d):\n    ones = bin(i).count('1')\n    z = d - ones\n    if ones >= n or z >= m: continue\n    xor = b[0][0]\n    x, y = 0, 0\n    for j in range(d):\n        if i&(1<<j):\n            x += 1\n        else:\n            y += 1\n        xor ^= b[x][y]\n    cntrs[x][xor] += 1\nsm = 0\nsleft = n + m - 2 - d\nfor i in range(1<<sleft):\n    ones = bin(i).count('1')\n    z = sleft - ones\n    if ones >= n or z >= m: continue\n    xor = b[n-1][m-1]\n    x, y = n-1, m-1\n    for j in range(sleft):\n        if i&(1<<j):\n            x -= 1\n        else:\n            y -= 1\n        xor ^= b[x][y]\n    xor ^= b[x][y] ^ k\n    sm += cntrs[x][xor]\nprint(sm)"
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
