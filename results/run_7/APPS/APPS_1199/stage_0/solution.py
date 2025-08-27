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
        _SRC = "n, m = map(int, input().split())\np = [0] * (m + 1)\nfor i in map(int, input().split()): p[i] += 1\nr, q = [], sorted((p[i], i) for i in range(1, m + 1))\nk = q[m - 1][0]\nprint(n - max(2 * k - n, 0))\nfor i in q: r.extend([str(i[1])] * i[0])\nprint('\\n'.join(i + ' ' + j for i, j in zip(*(r, r[k: ] + r[: k]))))"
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
