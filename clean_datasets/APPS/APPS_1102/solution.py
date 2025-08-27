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
        _SRC = "n, a = list(map(int, input().split()))\nx = list(map(int, input().split()))\n\na -= 1\n\nresult = x[a]\n\nfor i in range(1, n + 1):\n    le = a - i\n    rg = a + i\n\n    le_i = le >= 0 and le < n\n    rg_i = rg >= 0 and rg < n\n    if not le_i and not rg_i:\n        break\n\n    if le_i and not rg_i:\n        result += x[le]\n    elif not le_i and rg_i:\n        result += x[rg]\n    else:\n        if x[le] == x[rg] == 1:\n            result += 2\n\nprint(result)\n"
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
