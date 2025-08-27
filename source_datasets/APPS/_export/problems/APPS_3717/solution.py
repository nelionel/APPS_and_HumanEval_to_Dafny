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
        _SRC = "def excl_max_list(a):\n    first_max = max(a)\n    imax = a.index(first_max)\n    second_max = max(a[:imax] + a[imax + 1:])\n    return [second_max if elem == first_max else first_max for elem in a]\n\ndef excl_min_list(a):\n    first_min = min(a)\n    imin = a.index(first_min)\n    second_min = min(a[:imin] + a[imin + 1:])\n    return [second_min if elem == first_min else first_min for elem in a]\n\nn = int(input())\nrectangles = [tuple(map(int, input().split())) for i in range(n)]\nlefts = [l for l, d, r, u in rectangles]\nrights = [r for l, d, r, u in rectangles]\ndowns = [d for l, d, r, u in rectangles]\nups = [u for l, d, r, u in rectangles]\n\nmax_lefts = excl_max_list(lefts)\nmax_downs = excl_max_list(downs)\nmin_rights = excl_min_list(rights)\nmin_ups = excl_min_list(ups)\n\nfor i in range(n):\n    if max_lefts[i] <= min_rights[i] and max_downs[i] <= min_ups[i]:\n        print(max_lefts[i], max_downs[i])\n        break\n"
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
