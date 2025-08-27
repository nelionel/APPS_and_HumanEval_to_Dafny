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
        _SRC = "from collections import defaultdict as dd\nfor _ in range(int(input())):\n    n=int(input())\n    a=list(map(int,input().split()))\n    d=dd(int)\n    for i in a:\n        d[i]+=1\n    ma=0\n    r=len(d.keys())\n    for i in d.keys():\n        ma=max(ma,min(d[i]-1,r),min(d[i],r-1))\n    print(ma)"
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
