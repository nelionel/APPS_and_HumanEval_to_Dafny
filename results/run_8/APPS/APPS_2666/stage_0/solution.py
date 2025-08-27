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
        _SRC = "\n\ntry:\n n,k = map(int,input().split())\n x = [int(input()) for _ in range(n)]\n k = k//2\n dp = [0]*(k+1)\n for i in range(k+1):\n  dp[i] = [0]*n\n #print(dp)\n for i in range(1,k+1):\n  #print(\"*\",dp[i-1][0])\n  diff = (-1)*x[0]\n  for j in range(1,n):\n   diff = max(dp[i-1][j]-x[j],diff)\n   dp[i][j] = max(dp[i][j-1],diff+x[j])\n print(dp[k][n-1])\nexcept:\n pass"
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
