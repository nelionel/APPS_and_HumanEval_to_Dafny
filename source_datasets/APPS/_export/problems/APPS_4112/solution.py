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
        _SRC = "n, k, x = list(map(int, input().split()))\na = [None] + list(map(int, input().split()))\n\nlo, hi = 0, 10 ** 9 * 5000\nq = [None] * (n + 1)\n\ndef get(mid):\n    f, r = 0, 0\n    q[0] = 0, 0, 0\n    for i in range(1, n + 1):\n        if q[r][2] == i - k - 1: r += 1\n        cur = q[r][0] + a[i] - mid, q[r][1] + 1, i\n        while r <= f and q[f] <= cur: f -= 1\n        f += 1\n        q[f] = cur\n    if q[r][2] == n - k: r += 1\n    return q[r]\n\nwhile lo < hi:\n    mid = (lo + hi + 1) >> 1\n    _, cnt, _ = get(mid)\n    if cnt >= x:\n        lo = mid\n    else:\n        hi = mid - 1\n\nsm, _, _ = get(lo)\nans = max(-1, sm + x * lo)\nprint(ans)\n"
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
