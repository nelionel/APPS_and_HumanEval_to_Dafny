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
        _SRC = "n=int(input())\nc=set('qwertyuiopasdfghjklzxcvbnm')\nch=False\nk=0\nfor i in range(n-1):\n    s=input()\n    if ch:\n        if s[0]!='.':\n            k+=1\n    else:\n        if s[0]=='.':\n            c.difference_update(set(s[2:]))\n        elif s[0]=='!':\n            c.intersection_update(set(s[2:]))\n        else:\n            if s[2] in c:\n                c.remove(s[2])\n        if len(c)==1:\n            ch=True\ninput()\nprint(k)"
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
