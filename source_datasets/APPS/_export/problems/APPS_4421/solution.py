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
        _SRC = "n, k = map(int, input().split())\nD = list(map(int, input().split()))\nz = {i: 0 for i in range(k)}\nfor i in range(n):\n    z[D[i] % k] += 1\ncnt = z[0] // 2\nfor q in range(1, k // 2 + k % 2):\n    cnt += min(z[q], z[k - q])\nif k % 2 == 0:\n    cnt += z[k // 2] // 2\nprint(cnt * 2)"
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
