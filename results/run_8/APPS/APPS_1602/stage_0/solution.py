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
        _SRC = "import sys\n\nn = int(sys.stdin.readline().strip())\na = list(map(int, sys.stdin.readline().strip().split()))\nb = a[:]\nC = [0] * n\nx = [0] * n\nfor i in range (0, 40):\n    for j in range (0, n):\n        x[j] = b[j] % 2\n        b[j] = b[j] // 2\n    if sum(x) == 1:\n        for j in range (0, n):\n            if x[j] == 1:\n                C[j] = C[j] + 2 ** i\nl = C.index(max(C))\nprint(\" \".join(list(map(str, [a[l]]+a[0:l]+a[l+1:]))))\n"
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
