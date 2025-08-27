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
        _SRC = "n = int(input())\na = [[], []]\na[0] = list(map(int, input().split()))\na[1] = list(map(int, input().split()))\nb = list(map(int, input().split()))\nans = float('+inf')\nfor i in range(n):\n\tfor j in range(n):\n\t\tif i == j:\n\t\t\tcontinue\n\t\tcur = sum(a[1][i:]) + sum(a[0][:i]) + sum(a[0][:j]) +  sum(a[1][j:]) + b[i] + b[j]\n\t\tans = min(ans, cur)\nprint(ans)\n"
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
