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
        _SRC = "t=int(input())\nfor i in range(t):\n    n,s,k=list(map(int,input().split()))\n    a=list(map(int,input().split()))\n    s=s-1\n    for i in range(n):\n        if (s-i)>-1:\n            if not (s-i+1) in a:\n                print(i)\n                break\n        if (s+i)<n:\n            if not (s+i+1) in a:\n                print(i)\n                break\n"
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
