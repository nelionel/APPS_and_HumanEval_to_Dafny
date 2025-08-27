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
        _SRC = "from math import *\nfrom sys import *\nfrom queue import *\nfrom decimal import *\n\nn,n1,n2=(int(z) for z in input().split())\ns=[int(z) for z in input().split()]\ns.sort()\nfor i in range(n//2):\n  s[i],s[n-1-i]=s[n-1-i],s[i]\nsum1=0\nsum2=0\nif n1>n2:\n  n1,n2=n2,n1\nfor i in range(n1):\n  sum1+=s[i]\nfor i in range(n1,n1+n2):\n  sum2+=s[i]\nprint(Decimal(sum1)/Decimal(n1)+Decimal(sum2)/Decimal(n2))"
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
