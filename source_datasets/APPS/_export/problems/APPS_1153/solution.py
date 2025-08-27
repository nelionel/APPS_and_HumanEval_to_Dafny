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
        _SRC = "n,m=list(map(int,input().split()))\nx=list(map(int,input().split()))\ny=list(map(int,input().split()))\ni,j=0,0\ns=0\ns1=0\ns2=0\nwhile i<n and j<m:\n    if x[i]+s1==y[j]+s2:\n        s+=1\n        i+=1\n        j+=1\n        s1=0\n        s2=0\n    elif x[i]+s1>y[j]+s2:\n        s2+=y[j]\n        j+=1\n    else:\n        s1+=x[i]\n        i+=1\nprint(s)\n"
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
