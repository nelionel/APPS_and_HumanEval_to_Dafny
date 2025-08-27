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
        _SRC = "from bisect import bisect_left\nn,m = map(int, input().split())\npy = []\nl = [[] for _ in range(n+1)]\nfor _ in range(m):\n  p,y = map(int, input().split())\n  l[p].append(y)\n  py.append((p,y))\n  \nfor i in l: i.sort()\n\nfor p,y in py:\n  s = str(p)\n  t = str(bisect_left(l[p],y)+1)\n  ans = \"0\"*(6-len(s))+s + \"0\"*(6-len(t))+t\n  print(ans)"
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
