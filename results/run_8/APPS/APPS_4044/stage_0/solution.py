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
        _SRC = "\na,b,x=list(map(int,input().split()))\nif(a>b):\n    s='0'\n    a-=1\nelse:\n    s='1'\n    b-=1\nfor i in range(x-1):\n    if(s[-1]=='1'):\n        s+='0'\n        a-=1\n    else:\n        s+='1'\n        b-=1\nif(s[-1]=='1'):\n    s+='1'*(b)\n    s+='0'*a\nelse:\n    s+='0'*a\n    s+='1'*b\nprint(s)\n\n"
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
