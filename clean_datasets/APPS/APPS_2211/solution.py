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
        _SRC = "\ndef count(p, s):\n    start = 0\n    c = 0\n    while True:\n        try:\n            pos = s.index(p, start)\n            c += 1\n            start = pos + 1\n        except ValueError:\n            return c\n\ns = input()\nn = int(input())\n\npravs = []\nfor i in range(n):\n    p, l, r = input().split()\n    l = int(l); r = int(r)\n    pravs.append((p, l, r))\n\nvar = set()\nfor l in range(len(s)):\n    for r in range(l+1, len(s)+1):\n        pods = s[l:r]\n        for prav in pravs:\n            if not prav[1] <= count(pods, prav[0]) <= prav[2]:\n                break\n        else:\n            var.add(pods)\n\nprint(len(var))\n"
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
