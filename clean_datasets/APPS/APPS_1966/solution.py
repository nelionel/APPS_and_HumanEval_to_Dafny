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
        _SRC = "from itertools import permutations\n\nn = int(input())\n\np1, _, p2, _, p3, _, p4 = [input() for _ in range(n)], input(), [input() for _ in range(n)], input(), [input() for _ in range(n)], input(), [input() for _ in range(n)]\n\ndef count(a,b,c,d):\n    board = [a[i] + b[i] for i in range(n)] + [c[i] + d[i] for i in range(n)]\n\n    res = 0\n    for i in range(2*n):\n        for j in range(2*n):\n            clr = '1' if (i+j)%2 == 0 else '0'\n            res += board[i][j] != clr\n    return res\n\nprint(min(count(*p) for p in permutations([p1, p2, p3, p4])))\n"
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
