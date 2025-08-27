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
        _SRC = "__author__ = 'sonerik'\n\nimport sys\n\ninp = sys.stdin\n# inp = open(\"a.txt\")\n\np, q, l, r = map(int, inp.readline().strip().split())\n\nz, x = [], []\n\nfor i in range(p):\n    a_i, b_i = map(int, inp.readline().strip().split())\n    z += [i for i in range(a_i, b_i+1)]\n\nz_set = set(z)\n\nfor i in range(q):\n    c_i, d_i = map(int, inp.readline().strip().split())\n    x += [i for i in range(c_i, d_i+1)]\n\ncnt = 0\n\nfor i in range(l, r+1):\n    new_x = [j + i for j in x]\n    new_x_set = set(new_x)\n    if new_x_set.intersection(z_set):\n        cnt += 1\n\nprint(cnt)"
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
