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
        _SRC = "n, k, m = map(int, input().split())\na = list(map(int, input().split()))\n\nall = [0] * m\nfor x in a:\n\tall[x % m] += 1\n\nwas = 0\nfor i in range(m):\n\tif(all[i] >= k and was == 0):\n\t\tprint(\"Yes\")\n\t\tfor x in a:\n\t\t\tif(x % m == i and was < k):\n\t\t\t\tprint(x, end = ' ')\n\t\t\t\twas += 1\n\nif (was != k):\n\tprint(\"No\")\t\n\t\t\n\t"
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
