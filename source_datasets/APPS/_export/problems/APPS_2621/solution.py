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
        _SRC = "for _ in range(int(input())):\n    n, m, k = list(map(int, input().split()))\n    H = list(map(int, input().split()))\n    ans = 'YES'\n    for i in range(n - 1):\n        h1 = H[i]\n        h2 = H[i + 1]\n        if h1 >= h2:\n            if h2 >= k:\n                m += (h1 - h2) + k\n            else:\n                m += h1\n        else:\n            if h2 > h1 + m + k:\n                ans = 'NO'\n                break\n            elif h2 <= k:\n                m += h1\n            elif (h2 - h1) <= k:\n                m += k - (h2 - h1)\n            else:\n                m -= h2 - h1 - k\n    print(ans)\n"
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
