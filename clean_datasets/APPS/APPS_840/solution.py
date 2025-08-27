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
        _SRC = "def can_make(a, b, k, n):\n    k2 = k\n    for t, v in zip(a, b):\n        diff = v - t * n\n        if diff < 0:\n            k2 += diff\n\n    return k2 >= 0\n\ndef main():\n    n, k = list(map(int, input().split()))\n    a = list(map(int, input().split()))\n    b = list(map(int, input().split()))\n\n    lo = 0\n    hi = 3 * 10**9\n    while lo + 1 < hi:\n        mid = (lo + hi) // 2\n        if can_make(a, b, k, mid):\n            lo = mid\n        else:\n            hi = mid\n\n    print(lo)\n\nmain()\n"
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
