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
        _SRC = "s=input()\nans=0\n\ni=1\npast=int(s[0])\nc=1\nans=1\nwhile(i<len(s)):\n    if(int(s[i])+past==9):\n        c+=1\n        past=int(s[i])\n    else:\n        if(c%2==1 and c!=1):\n            ans*=(c//2+1)\n        c=1\n        past=int(s[i])\n    i+=1\nif(c!=1 and c%2==1):\n    ans*=(c//2+1)\n\n    \nprint(ans)\n        \n    \n    \n"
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
