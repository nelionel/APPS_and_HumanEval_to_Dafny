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
        _SRC = "from copy import deepcopy\nn,m = map(int,input().split())\na = list(map(int,input().split()))\nb = [list(map(int,input().split())) for i in range(m)]\nbest1 = -1\nbest2 = -1\nbest3 = []\nfor i in range(n):\n    tmp = 0\n    tmp2 = 0\n    tmp3 = []\n    c = deepcopy(a)\n    for j in range(m):\n        x,y = b[j]\n        x-=1;y-=1\n        if x<= i and i <= y:\n            continue\n        for k in range(x,y+1):\n            c[k] -= 1\n        tmp3.append(j+1)\n        tmp2 += 1\n    kon = max(c)-min(c)\n    if best1 < kon:\n        best1 = kon\n        best2 = tmp2\n        best3 = tmp3\nprint(best1)\nprint(best2)\nprint(*best3)"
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
