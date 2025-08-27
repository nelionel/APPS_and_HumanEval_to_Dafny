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
        _SRC = "q = int(input())\nfor ii in range(q):\n\tn,x = map(int,input().split())\n\tl = list(map(int,input().split()))\n\tpar = 0\n\tnpar = 0\n\tfor i in l:\n\t\tif i%2 == 1:\n\t\t\tnpar += 1\n\t\telse:\n\t\t\tpar += 1\n\tif x == n:\n\t\tif npar%2 == 1:\n\t\t\tprint(\"Yes\")\n\t\telse:\n\t\t\tprint(\"No\")\n\telse:\n\t\tif npar > 0 and par > 0:\n\t\t\tprint(\"Yes\")\n\t\telse:\n\t\t\tif par == 0:\n\t\t\t\tif x%2 == 1:\n\t\t\t\t\tprint(\"Yes\")\n\t\t\t\telse:\n\t\t\t\t\tprint(\"No\")\n\t\t\telse:\n\t\t\t\tprint(\"No\")"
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
