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
        _SRC = "h,w = map(int,input().split())\ns = [list(input()) for i in range(h)]\nhh = -1\ntmp = -1\nfor k,i in enumerate(s):\n    a = i.count('*')\n    if tmp < a:\n        tmp = a\n        hh = k\n\nt = [list(i) for i in list(zip(*s))]\nww = -1\ntmp = -1\nfor k,i in enumerate(t):\n    a = i.count('*')\n    if tmp < a:\n        tmp = a\n        ww = k\n\nif s[hh][ww] != '*':\n    print('NO')\n    return\n\nif hh in (0, h - 1) or ww in (0, w - 1):\n    print('NO')\n    return\n\nif '.' in (s[hh-1][ww], s[hh+1][ww], s[hh][ww-1], s[hh][ww+1]):\n    print('NO')\n    return\n\ncnt = 1\nfor i in range(hh - 1, -1, -1):\n    if s[i][ww] == '.':\n        break\n    cnt += 1\nfor i in range(ww - 1, -1, -1):\n    if s[hh][i] == '.':\n        break\n    cnt += 1\nfor i in range(hh + 1, h):\n    if s[i][ww] == '.':\n        break\n    cnt += 1\nfor i in range(ww + 1, w):\n    if s[hh][i] == '.':\n        break\n    cnt += 1\n\nfor i in range(h):\n    for j in range(w):\n        cnt -= (s[i][j] == '*')\n\nif cnt != 0:\n    print('NO')\nelse:\n    print('YES')"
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
