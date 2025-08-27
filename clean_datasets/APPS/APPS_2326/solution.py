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
        _SRC = "3\n\nMOD = 998244353\n\ndef solve(N, A):\n    dp = [[0] * N for _ in range(N + 1)]\n    dp[0][0] = 1\n\n    for i in range(N):\n        for j in range(N):\n            c = dp[i][j]\n\n            dp[i + 1][j] += c\n            dp[i + 1][j] %= MOD\n\n            if j == 0:\n                if A[i] > 0 and A[i] < N:\n                    dp[i + 1][A[i]] += c\n                    dp[i + 1][A[i]] %= MOD\n            else:\n                dp[i + 1][j - 1] += c\n                dp[i + 1][j - 1] %= MOD\n\n    return (dp[N][0] + MOD - 1) % MOD\n\n\ndef main():\n    N = int(input())\n    A = [int(e) for e in input().split(' ')]\n    assert len(A) == N\n    print(solve(N, A))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
