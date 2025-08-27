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
        _SRC = "T=int(input())\nanswer=[]\nfor t in range(T):\n    A,B=input().split()\n    A=int(A)\n    B=int(B)\n    x=0\n    if(A>B):\n        r=B\n        B=A\n        A=r\n    while(A>0 and B>0):\n        r=B//A\n        x+=r\n        r*=A\n        B=B-r\n        if(A>B):\n            r=B\n            B=A\n            A=r\n    answer.append(x)\n\nfor t in range(T):\n    print(answer[t])\n\n        \n"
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
