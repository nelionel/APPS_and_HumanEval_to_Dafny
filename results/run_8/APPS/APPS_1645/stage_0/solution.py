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
        _SRC = "n=int(input())\na=list(int(i) for i in input().split())\np=[0]*(n+1)\nfor i in range(0,n) :\n\tp[i+1]+=p[i]+a[i]\nok=dict()\nans,l=0,0\nfor i in range(n+1) :\n\tif p[i] in ok :\n\t\tok[p[i]]+=1\n\telse :\n\t\tok[p[i]]=1\n\twhile ok[p[i]]>1:\n\t\tok[p[l]]-=1\n\t\tl+=1\n\tans+=(i-l+1)\nprint(ans-n-1)\n\n\n"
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
