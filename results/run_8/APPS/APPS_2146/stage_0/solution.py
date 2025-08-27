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
        _SRC = "n = int(input())\na = list([int(x) - 1 for x in input().split()])\n\ncnt = 0\ncurr = [0]\nv = [0 for _ in range(n)]\nr = [0 for _ in range(n)]\n\nlvl = 0\nwhile cnt < n:\n    nxt = []\n    for i in curr:\n        if v[i]:\n            continue\n        v[i] = 1\n        r[i] = lvl\n        cnt += 1\n        if i > 0 and not v[i-1]:\n            nxt.append(i - 1)\n        if i < n - 1 and not v[i+1]:\n            nxt.append(i + 1)\n        if not v[a[i]]:\n            nxt.append(a[i])\n    curr = nxt\n    lvl += 1\nprint(' '.join(map(str,r)))\n"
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
