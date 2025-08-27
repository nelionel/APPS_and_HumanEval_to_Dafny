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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\nl=[0]*(n+1)\nl2=[0]*(n+1)\nfor i in a:\n    l[i]+=1\n\nfor i in range(1,n+1):\n    l2[i]=l[i]*(l[i]-1)//2\nsum_l=sum(l2)\nfor i in range(1,n+1):\n    print((sum_l-(l[a[i-1]]-1)))\n"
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
