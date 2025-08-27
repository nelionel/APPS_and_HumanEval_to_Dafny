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
        _SRC = "n = int(input())\np = lambda a,b: print(a+1,b+1)\nif n % 4 > 1:\n\tprint(\"NO\")\nelse:\n\tprint(\"YES\")\n\tfor i in range(n%4,n,4):\n\t\tfor x in range(2):\n\t\t\tfor j in range(i): p(j,i+2*x)\n\t\t\tp(i+2*x,i+2*x+1)\n\t\t\tfor j in range(i,0,-1): p(j-1,i+2*x+1)\n\t\tp(i,i+3)\n\t\tp(i+1,i+2)\n\t\tp(i,i+2)\n\t\tp(i+1,i+3)\n"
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
