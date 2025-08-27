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
        _SRC = "#python33\ndef program():\n    num=-1\n    R=[]\n    L=[]\n    n=int (eval(input ()))\n    for i in range(n):\n        l,r=((list(map(int,input().split()))))  \n        R.append(r)\n        L.append(l)  \n    MAXR=max(R)\n    MINL=min(L)\n\n    for i in range(n):\n        if R[i] == MAXR and L[i] == MINL:\n            print(i+1)\n            return \n\n    print(num)    \nprogram()       \n"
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
