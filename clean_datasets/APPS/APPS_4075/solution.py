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
        _SRC = "n,m = map(int,input().split())\ns = [list(map(int,input().split())) for i in range(m)]\np = list(map(int,input().split()))\nans = 0\nfor i in range(2 ** n):\n    t = ['off'] * n\n    x = i\n    j = 0\n    while x > 0:\n        if x % 2 != 0:\n            t[j] = 'on'\n        x = x // 2\n        j += 1\n    flg = True\n    for j in range(m):\n        z = 0\n        for k in range(1,s[j][0]+1):\n            if t[s[j][k]-1] == 'on':\n                z += 1\n        if z % 2 != p[j]:\n            flg = False\n            break\n    if flg:\n        ans += 1\nprint(ans)"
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
