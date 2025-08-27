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
        _SRC = "s=input().split()\nfor i in range(3):\n    s[i]=int(s[i])\ns.sort()\n\n\nans=s[0]//3 +s[1]//3 +s[2]//3\n\nx=s[0]%3\ny=s[1]%3\nz=s[2]%3\nif(x==0 and y==z==2 and s[0]!=0):\n    ans+=1\nif(y==0 and x==z==2 and s[1]!=0):\n    ans+=1\nif(z==0 and y==x==2 and s[2]!=0):\n    ans+=1\n\nans+=min(x,y,z)\nprint(ans)\n\n"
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
