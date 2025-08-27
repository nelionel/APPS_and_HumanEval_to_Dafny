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
        _SRC = "def f():\n    n, m = map(int, input().split())\n    t = [input() for j in range(n)]\n\n    p = [''.join(i) for i in zip(*t)]\n    if h(p): return 1\n\n    i = 0\n    while i < n and not 'B' in t[i]: i += 1\n\n    while i < n:\n        a = t[i].find('B')\n        if a < 0:\n            i += 1\n            break\n        b = t[i].rfind('B')\n        if 'W' in t[i][a: b + 1]: return 1\n\n        for j in range(i + 1, n):\n            if a > 0 and t[j][a - 1] == 'B' and t[j][b] == 'W': return 1\n            if b < m - 1 and t[j][b + 1] == 'B' and t[j][a] == 'W': return 1\n        i += 1\n\n    while i < n:\n        if 'B' in t[i]: return 1\n        i += 1    \n\n    return 0  \n            \ndef h(t):\n    i, n = 0, len(t)\n    while i < n and not 'B' in t[i]: i += 1\n\n    while i < n:\n        a = t[i].find('B')\n        if a < 0:\n            i += 1\n            break\n        b = t[i].rfind('B')\n        if 'W' in t[i][a: b + 1]: return 1\n        i += 1\n\n    while i < n:\n        if 'B' in t[i]: return 1\n        i += 1    \n\n    return 0          \n    \nprint('YNEOS'[f():: 2])"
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
