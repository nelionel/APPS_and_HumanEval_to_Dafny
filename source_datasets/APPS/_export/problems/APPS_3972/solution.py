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
        _SRC = "# dp[i] := i \u9805\u76ee\u4ee5\u964d\u3092\u898b\u305f\u3068\u304d\u306e\u5834\u5408\u306e\u6570\n#       = dp[i+1] + (\u03a3_{3<=d<=N-1} dp[i+d]) + (n-1)**2\n\n# i \u9805\u76ee\u3068 i+1 \u9805\u76ee\u306b\u3064\u3044\u3066\u3001\n#   (1) i \u9805\u76ee\u304c 1 \u306e\u5834\u5408\n#   (2) i \u9805\u76ee\u304c 1 \u3067\u7121\u304f\u3001i+1 \u9805\u76ee\u304c 1 \u306e\u5834\u5408\n#   (3) i \u9805\u76ee\u3082 i+1 \u9805\u76ee\u3082 1 \u3067\u7121\u3044\u5834\u5408\n# \u3067\u5834\u5408\u5206\u3051\u3057\u3066\u305d\u308c\u305e\u308c\u3092\u8db3\u3057\u3066\u3044\u308b\n# \u3053\u308c\u3092\u7d2f\u7a4d\u548c\u3067\u9ad8\u901f\u5316\u3059\u308b\n\n# \u521d\u671f\u5316\u304c\u3084\u3084\u3053\u3057\u3044\n\nN = int(input())\nmod = 10**9+7\ndp = [N] * (N+1)\ndp[N-1] = N\ndp[N-2] = N*N\nc = N * (N+1) + N-1\nconst = (N-1)**2\nfor i in range(N-3, -1, -1):\n    ans = c - dp[i+2] + const\n    dp[i] = ans\n    c = (c + ans - 1) % mod\nprint((dp[0]%mod))\n"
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
