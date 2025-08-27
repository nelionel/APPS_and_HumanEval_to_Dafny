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
        _SRC = "n,m,k = (int(i) for i in input().split())\nr = []\nfor i in range(m):\n    u,v,p = (int(i) for i in input().split())\n    r += [(p,u,v)]\nif k == 0:\n    print(-1)\n    return\nelse:\n    s = list(map(int,input().split()))\n    sklad = [False]*n\n    for i in range(len(s)):\n        sklad[s[i]-1] = True\n        \n    ans = 10**10\n    for i in range(len(r)):\n        if sklad[r[i][1]-1] != sklad[r[i][2]-1]:\n            ans = min(ans,r[i][0])\n            \nif ans == 10**10:\n    print(-1)\nelse:\n    print(ans)"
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
