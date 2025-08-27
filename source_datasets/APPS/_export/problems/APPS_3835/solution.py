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
        _SRC = "n = int(input())\nA = [list(map(int, input().split())) for _ in range(n)]\nx = A[0][1]\ny = A[1][2]\nz = A[0][2]\np = (x * y * z) ** 0.5\na1 = p // y\na2 = p // z\na3 = p // x\nans = [round(a1), round(a2), round(a3)]\nfor i in range(3, n):\n    ans.append(round(A[0][i] // a1))\nprint(' '.join(list(map(str, ans))))"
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
