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
        _SRC = "def f(t, k):\n    i, j = 0, 1\n    s, d = 0, t[0]\n    n = len(t)\n    while j <= n:\n        if d > k:\n            d -= t[i]\n            i += 1\n        elif d == k:\n            if t[i] and (j == n or t[j]): s += 1\n            else:\n                a, b = i - 1, j - 1\n                while j < n and t[j] == 0: j += 1\n                while t[i] == 0: i += 1\n                s += (i - a) * (j - b)\n            if j < n: d += t[j]\n            d -= t[i]\n            i += 1\n            j += 1                \n        else:\n            if j < n: d += t[j]\n            j += 1\n    return s\n\ns, n = 0, int(input())\nt = list(map(int, input()))\nif n:\n    k = sum(t)\n    if k == 0: print(0)\n    else:\n        p = [(i, n // i) for i in range(max(1, n // k), int(n ** 0.5) + 1) if n % i == 0]\n        for a, b in p:\n            if a != b: s += 2 * f(t, a) * f(t, b)\n            else:\n                k = f(t, a)\n                s += k * k\n        print(s)\nelse:\n    n = len(t)\n    m = n * (n + 1)\n    s = j = 0\n    while j < n:\n        if t[j] == 0:\n            i = j\n            j += 1\n            while j < n and t[j] == 0: j += 1\n            k = ((j - i) * (j - i + 1)) // 2\n            s += k\n        j += 1\n    print((m - s) * s)"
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
