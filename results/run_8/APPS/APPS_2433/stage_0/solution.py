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
        _SRC = "for i in range(int(input())):\n    a,b,c=map(int,input().split())\n    x,y=map(int,input().split())\n    ans=0\n    if x>y:\n        ans=ans+x*min(a//2,b)\n        a=(a-2*min(a//2,b))\n        ans=ans+y*min(a//2,c)\n    else :\n        ans=ans+y*min(a//2,c)\n        a=(a-2*min(a//2,c))\n        ans=ans+x*min(a//2,b)\n    print(ans)"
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
