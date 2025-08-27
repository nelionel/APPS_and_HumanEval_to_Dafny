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
        _SRC = "s=input()\ndp=[[0,0,0] for i in range(len(s))]\nfor i in range(len(s)):\n    if s[i]=='a':\n        dp[i][0]=dp[i-1][0]+1\n        dp[i][1]=dp[i-1][1]\n        dp[i][2]=max(dp[i-1][1]+1,dp[i-1][2]+1)\n    else:\n        dp[i][0]=dp[i-1][0]\n        dp[i][1]=max(dp[i-1][0]+1,dp[i-1][1]+1)\n        dp[i][2]=dp[i-1][2]\ne=len(s)-1\nprint(max(dp[e][0],dp[e][1],dp[e][2]))\n"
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
