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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\nmm=max(a)\nmmm=min(a)\nif mmm!=mm-2:\n    print(n)\n    print(*a)\nelse:\n    q,w,e=0,0,0\n    for i in a:\n        if i==mm:\n            e+=1\n        elif i==mmm:\n            q+=1\n        else:\n            w+=1\n    y=w%2+q+e\n    p=max(q,e)-min(q,e)\n    u=p+w\n    if y<u:\n        print(y)\n        print(*([mm]*(e+w//2)+[mmm]*(q+w//2)+[mm-1]*(w%2)))\n    else:\n        print(u)\n        if q>e:\n            print(*([mmm]*p+(n-p)*[mmm+1]))\n        else:\n            print(*([mm]*p+(n-p)*[mm-1]))\n"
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
