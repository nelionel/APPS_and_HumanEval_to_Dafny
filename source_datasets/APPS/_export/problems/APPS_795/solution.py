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
        _SRC = "import math\n\ndef gcd(x, y):\n    if(y == 0):\n        return x\n    else:\n        return gcd(y,x%y)\n\nn = int(input())\nans = 0\nm = int(math.sqrt(n))\nfor a in range(1,m+1):\n    for b in range(a,m+1):\n        c = a*a+b*b\n        if(c > n):\n            break \n        if((b-a) % 2 == 0 or gcd(a,b) != 1):\n            continue\n        ans += n//c \nprint(ans)\n"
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
