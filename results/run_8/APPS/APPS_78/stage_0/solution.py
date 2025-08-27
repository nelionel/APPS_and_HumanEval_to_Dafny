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
        _SRC = "from math import factorial\n\n\ndef lol(n):\n    if n == 1:\n        yield [0]\n        yield [1]\n    else:\n        for p in lol(n - 1):\n            p.append(0)\n            yield p\n            p[-1] = 1\n            yield p\n            p.pop()\n\n\ndef sp(g1, g2, g3, f):\n    if g1 == 0:\n        if g2 == g3:\n            return 2\n        elif abs(g2 - g3) == 1:\n            return 1\n        else:\n            return 0\n    elif g2 == 0:\n        if g1 == g3:\n            return 2\n        elif abs(g1 - g3) == 1:\n            return 1\n        else:\n            return 0\n    elif g3 == 0:\n        if g2 == g1:\n            return 2\n        elif abs(g2 - g1) == 1:\n            return 1\n        else:\n            return 0\n    else:\n        if f == 1:\n            b = sp(g1, g2 - 1, g3, 2)\n            c = sp(g1, g2, g3 - 1, 3)\n            return b + c\n        elif f == 2:\n            a = sp(g1 - 1, g2, g3, 1)\n            c = sp(g1, g2, g3 - 1, 3)\n            return a + c\n        elif f == 3:\n            a = sp(g1 - 1, g2, g3, 1)\n            b = sp(g1, g2 - 1, g3, 2)\n            return a + b\n        else:\n            a = sp(g1 - 1, g2, g3, 1)\n            b = sp(g1, g2 - 1, g3, 2)\n            c = sp(g1, g2, g3 - 1, 3)\n            return a + b + c\n\n\nn, T = map(int, input().split())\nS = []\ncnt = 0\nM = 10 ** 9 + 7\nfor i in range(n):\n    S.append(list(map(int, input().split())))\nfor p in lol(n):\n    d = 0\n    g1, g2, g3 = 0, 0, 0\n    for i in range(n):\n        if p[i]:\n            d += S[i][0]\n            if S[i][1] == 1:\n                g1 += 1\n            elif S[i][1] == 2:\n                g2 += 1\n            elif S[i][1] == 3:\n                g3 += 1\n    if d == T:\n        cnt += factorial(g1) * factorial(g2) * factorial(g3) * sp(g1, g2, g3, 0)\n        cnt %= M\nprint(cnt)"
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
