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
        _SRC = "from bisect import bisect_left\n\nM = 998244353\n\ndef pw(x, y):\n    if y == 0:\n        return 1\n    res = pw(x, y//2)\n    res = res * res % M\n    if y % 2 == 1:\n        res = res * x % M\n    return res\n\ndef cal(x, y):\n    y += x - 1\n    res = 1\n    for i in range(1, x + 1):\n        res = res * (y - i + 1)\n        res = res * pw(i, M - 2) % M\n    return res % M\n\nn = int(input())\na = []\nb = []\nres = 1\nfor i in range(n):\n    a.append(list(map(int, input().split())))\n    res = res * (a[-1][1] + 1 - a[-1][0]) % M\n    b.append(a[-1][0])\n    b.append(a[-1][1] + 1)\n    b = set(b)\n    b = sorted(list(b))\n\ng = [b[i + 1] - b[i] for i in range(len(b) - 1)]\n\nfor i in range(n):\n    a[i][0] = bisect_left(b, a[i][0])\n    a[i][1] = bisect_left(b, a[i][1] + 1)\n\na = a[::-1]\n\nf = [[0 for _ in range(len(b))] for __ in range(n)]\n\nfor i in range(a[0][0], len(b)):\n    if i == 0:\n        f[0][i] = g[i]\n    else:\n        if i < a[0][1]:\n            f[0][i] = (f[0][i - 1] + g[i]) % M\n        else:\n            f[0][i] = f[0][i - 1]\n        \nfor i in range(1, n):\n    for j in range(a[i][0], len(b)):\n        if j > 0:\n            f[i][j] = f[i][j - 1]\n        if j < a[i][1]:\n            for k in range(i, -1, -1):\n                if a[k][1] <= j or j < a[k][0]:\n                    break\n                if k == 0 or j != 0:\n                    tmp = cal(i - k + 1, g[j])\n                    if k > 0:\n                        f[i][j] += f[k - 1][j - 1] * tmp % M\n                    else:\n                        f[i][j] += tmp\n                    f[i][j] %= M\n                    \n#print(f)\n#print(f[n - 1][len(b) - 1], res)\nprint(f[n - 1][len(b) - 1] * pw(res, M - 2) % M)\n"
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
