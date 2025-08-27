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
        _SRC = "import sys\n\n\n\nn = int(sys.stdin.readline().strip())\ns = sys.stdin.readline().strip()\n\ndp = [[-1] * (n + 1) for i in range(26)]\n\n\nfor c in range(26):\n    for j in range(n):\n        tst = 1 if s[j] == chr(c + 97) else 0\n        dp[c][1 - tst] = max(dp[c][1 - tst], 1)\n        for k in range(j + 1, n):\n            if s[k] == chr(c + 97):tst += 1\n            dp[c][k - j + 1 - tst] = max(dp[c][k - j + 1 - tst], k - j + 1)\n\n#for c in range(26):\n#    for j in range(n):\n#        dp[c][j + 1] = max(dp[c][j], dp[c][j + 1])\n\nq = int(sys.stdin.readline().strip())\n\nfor i in range(q):\n    m, c = [item for item in sys.stdin.readline().strip().split()]\n    m = int(m)\n    #print(max([dp[ord(c) - 97][u] for u in range(m + 1)]))\n    print(dp[ord(c) - 97][m]) if dp[ord(c) - 97][m] != -1 else print(n)"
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
