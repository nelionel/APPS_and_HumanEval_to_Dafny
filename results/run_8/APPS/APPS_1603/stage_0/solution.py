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
        _SRC = "n = int(input())\nv = list(map(int, input().split()))\nu = sorted(v)\ndv, du = [0] * (n + 1), [0] * (n + 1)\nans = list()\n\nfor i in range(1, n + 1):\n    dv[i] = dv[i-1] + v[i-1]\n    du[i] = du[i-1] + u[i-1]\n\nfor i in range(int(input())):\n    (t, l, r) = list(map(int, input().split()))\n    d = dv if t == 1 else du\n    ans.append(str(d[r] - d[l-1]))\n\nprint('\\n'.join(ans))\n"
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
