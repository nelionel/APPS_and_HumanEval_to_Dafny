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
        _SRC = "Mod=1000000007\ns=input()\nn=len(s)\na,b,c,d=1,0,0,0\nfor i in range(0,n):\n    if s[i]=='*':\n        a,b,c,d=0,(a+b+d)%Mod,0,0\n    elif s[i]=='?':\n        a,b,c,d=(a+b+c)%Mod,(a+b+d)%Mod,0,0\n    elif s[i]=='0':\n        a,b,c,d=0,0,(a+c)%Mod,0\n    elif s[i]=='1':\n        a,b,c,d=0,0,b,(a+c)%Mod\n    else:\n        a,b,c,d=0,0,0,(b+d)%Mod\nprint((a+b+c)%Mod)\n"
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
