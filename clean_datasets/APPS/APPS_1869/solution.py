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
        _SRC = "\nfrom sys import stdin\n\nn = int(stdin.readline())\na = list(map(int,stdin.readline().split()))\na = [0] + a\n\nans = n\n\ndp = [float(\"inf\")] * (n+1)\ndp[0] = 0\nfor i in range(1,n+1):\n\n    nmin = float(\"inf\")\n    for j in range(i-1,-1,-1):\n        if a[j] <= nmin:\n            dp[i] = min(dp[i] , dp[j] + max(0,a[i]-a[j]) + (i-j-1) )\n        nmin = min(nmin,a[j])\n\n#print (dp)\nfor i in range(n+1):\n    ans = min(ans , dp[i] + n-i)\nprint (ans)\n\n"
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
