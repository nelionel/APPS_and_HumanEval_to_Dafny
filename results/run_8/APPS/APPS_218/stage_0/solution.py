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
        _SRC = "n, p, q = list(map(int, input().split(\" \")))\ns=input()\n\nc=-1\n\nfor i in range (n+1):\n    for j in range (n+1):\n        if p*i+q*j==n:\n            c=i\n            d=j\n            break\n    if c!=-1:\n        break\n\nif c==-1:\n    print(-1)\nelse:\n    print(c+d)\n    for i in range (c):\n        print(s[p*i:p*(i+1)])\n    e=c*p\n    for j in range (d):\n        print(s[e+q*j:e+q*(j+1)])\n"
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
