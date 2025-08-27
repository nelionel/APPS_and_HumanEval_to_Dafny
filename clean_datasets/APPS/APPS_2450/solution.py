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
        _SRC = "inp=lambda :map(int,input().split())\ndef sol():\n    x,y,on,tw=inp()\n    res=0\n    for n in range(x):\n        s=input()\n        sm=0\n        for n in s:\n            if n=='.':\n                sm+=1\n            else:\n                a=sm*on\n                b=(sm//2)*tw+(sm%2)*on\n                res+=min(a,b)\n                sm=0\n        a=sm*on\n        b=(sm//2)*tw+(sm%2)*on\n        res+=min(a,b)\n    print(res)\n\nfor n in range(int(input())):\n    sol()"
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
