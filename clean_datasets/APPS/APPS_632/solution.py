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
        _SRC = "import sys\ninput = sys.stdin.readline\n\ndef mult_input():\n\treturn map(int,input().split())\n\ndef list_input():\n\treturn list(map(int,input().split()))\n\nfor nt in range(int(input())):\n\tn,k=map(int,input().split())\n\tfor i in range(2,n+1):\n\t\tif n%i==0:\n\t\t\tnum=i\n\t\t\tbreak\n\tprint (n+i+2*(k-1))"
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
