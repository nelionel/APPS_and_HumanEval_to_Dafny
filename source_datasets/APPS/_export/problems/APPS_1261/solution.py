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
        _SRC = "def f(n):\n    if n==1:return[1]\n    if n==2:return[1,2]\n    if n==3:return[1,1,3]\n    if n>3:\n        L=f(n//2)\n        for i in range(len(L)):L[i]*=2\n        return [1]*(n-n//2)+L\nL=f(int(input()))\ns=''\nfor i in L:s+=(str(i)+' ')\nprint(s)"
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
