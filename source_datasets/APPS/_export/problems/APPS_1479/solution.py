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
        _SRC = "n, m, k = list(map(int, str.split(input())))\nf = tuple([str.strip(input()) for _ in range(n)])\n\nr = []\nfor x in range(m):\n\n    cr = sum([f[y][x] == \"U\" for y in range(0, n, 2)])\n    for cx in range(max(0, x + 1 - n), x):\n\n        cr += f[x - cx][cx] == \"R\"\n\n    for cx in range(x + 1, min(m, n + x)):\n\n        cr += f[cx - x][cx] == \"L\"\n\n    r.append(cr)\n\nprint(str.join(\" \", list(map(str, r))))\n"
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
