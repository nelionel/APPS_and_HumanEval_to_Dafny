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
        _SRC = "from sys import stdin,stderr\ndef rl():\n    return [int(w) for w in stdin.readline().split()]\n\ndef solve(n, b):\n    f = [True for i in range(2*n+1)]\n    for x in b:\n        if not f[x]:\n            return [-1]\n        f[x] = False\n    a = []\n    for x in b:\n        a.append(x)\n        for y in range(x+1, 2*n+1):\n            if f[y]:\n                a.append(y)\n                f[y] = False\n                break\n        else:\n            return [-1]\n    return a\n\nt, = rl()\nfor _ in range(t):\n    print(*solve(rl()[0], rl()))\n"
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
