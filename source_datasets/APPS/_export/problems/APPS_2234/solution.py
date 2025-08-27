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
        _SRC = "for nt in range(int(input())):\n\tn,k = map(int,input().split())\n\tif k<n:\n\t\tif n%2==0:\n\t\t\tif k%2:\n\t\t\t\tprint (1)\n\t\t\telse:\n\t\t\t\tprint (0)\n\t\t\tcontinue\n\t\telse:\n\t\t\tif k%2:\n\t\t\t\tprint (0)\n\t\t\telse:\n\t\t\t\tprint (1)\n\t\t\tcontinue\n\tprint (k-n)"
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
