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
        _SRC = "from collections import deque\nfrom math import ceil\n \nn,d,a = map(int,input().split())\nM = [list(map(int,input().split())) for i in range(n)]\nM = sorted([(x,ceil(h/a)) for x,h in M])\n \nque = deque()\n \nans = 0\natack = 0\nfor x,h in M:\n  while len(que) > 0 and que[0][0] < x:\n    tx,ta = que.popleft()\n    atack -= ta      \n  \n  bomb_num = max(0, h-atack)\n  atack += bomb_num\n  ans += bomb_num\n  \n  if bomb_num > 0:\n    que.append([x+d*2,bomb_num])\n \nprint(ans)  "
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
