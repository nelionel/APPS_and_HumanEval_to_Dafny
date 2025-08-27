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
        _SRC = "from fractions import *\ndef solve():\n    n = int(input())\n    a = list(map(int,input().split()))\n    a.sort()\n    ans1 = 0\n    pres = a[0]\n    for i in range(1,n):\n        ans1+=i*a[i] -pres\n        pres+=a[i]\n    ans1 *= 2;\n    tmp = pres+ans1\n    tmp1 = n\n    s = Fraction(tmp,tmp1)\n    print(s.numerator,s.denominator)\n\nsolve()"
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
