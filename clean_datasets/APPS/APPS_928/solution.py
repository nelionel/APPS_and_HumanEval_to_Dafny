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
        _SRC = "N,K=map(int,input().split())\nA=list(map(int,input().split()))\n\nl=0\nr=0\ns=A[0]\nans=0\nwhile True:\n\n    if s>=K:\n        ans+=N-r\n        s-=A[l]\n        l+=1\n\n    else:\n        if r<N-1:\n            r+=1\n            s+=A[r]\n        else:\n            break\n    \nprint(ans)"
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
