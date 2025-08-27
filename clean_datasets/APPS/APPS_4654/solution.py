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
        _SRC = "t=int(input())\nfor i in range (t):\n    n,k=map(int,input().split())\n    if n-k+1>0 and (n-k+1)%2==1:\n        print(\"YES\")\n        print(*([1]*(k-1)), n-k+1)\n    elif n-k*2+2>0 and (n-k*2+2)%2==0:\n        print(\"YES\")\n        print(*([2]*(k-1)), n-k*2+2)\n    else:\n        print(\"NO\")"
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
