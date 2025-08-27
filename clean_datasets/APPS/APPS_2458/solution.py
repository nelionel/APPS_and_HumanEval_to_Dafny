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
        _SRC = "m = 1000000007\n(t, k) = [int(i) for i in input().split(' ')]\nn = 100000\ndp=[0]*(n+1)\n\ndp[0] = 1\nfor i in range(1, n+1):\n    dp[i] = (dp[i-1] + (0 if i-k < 0 else dp[i-k])) % m\n    \ns = [0]*(n+1)\ns[1] = dp[1]\ns[0] = 0\nfor i in range(2, n+1):\n    s[i] = (s[i-1] + dp[i]) % m\n \nfor _ in range(t):\n    (a, b) = [int(i) for i in input().split(' ')]\n    print((s[b] - s[a-1] + m) % m)\n    \n    \n"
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
