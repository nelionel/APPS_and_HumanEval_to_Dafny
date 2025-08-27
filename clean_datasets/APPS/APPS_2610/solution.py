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
        _SRC = "import os\nfrom io import BytesIO\n\n# input = BytesIO(os.read(0, os.fstat(0).st_size)).readline\n\n\ndef check(x, p):\n    i = x - 1\n    while i > -1 and a[i] <= p:\n        p -= a[i]\n        if i >= k - 1:\n            i -= k\n        else:\n            i -= 1\n    return i <= -1\n\n\nfor _ in range(int(input())):\n    n, p, k = map(int, input().split())\n    a = sorted(map(int, input().split()))\n    dp = [1000000000] * (n + 1)\n    dp[0] = 0\n    ans = 0\n    for i in range(1, n + 1):\n        dp[i] = dp[i - 1] + a[i - 1]\n        if i - k + 1 >= 0:\n            dp[i] = min(dp[i], dp[i - k] + a[i - 1])\n        if dp[i] <= p:\n            ans = i\n    print(ans)"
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
