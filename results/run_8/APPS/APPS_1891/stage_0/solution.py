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
        _SRC = "ii = lambda: int(input())\nmi = lambda: list(map(int, input().split()))\nli = lambda: list(mi())\nfrom bisect import bisect_left as lb, bisect_right as ub\n\nn, k, A, B = mi()\na = li()\na.sort()\n\ndef f(l, r):\n    cnt = ub(a, r) - lb(a, l)\n    if cnt == 0:\n        return A\n    if l == r:\n        return B * cnt\n    m = (l + r) >> 1\n    return min(B * cnt * (r - l + 1), f(l, m) + f(m + 1, r))\n\nprint(f(1, 2 ** n))\n"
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
