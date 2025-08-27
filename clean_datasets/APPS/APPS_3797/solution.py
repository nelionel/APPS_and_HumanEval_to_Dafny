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
        _SRC = "from collections import defaultdict\n\nMOD = 1000000007\niist = lambda: map(int,input().split())\n\nN,M = iist()\nQ = defaultdict(list)\nfor i in range(M):\n  l,r,x = iist()\n  Q[r].append((l,x))\n\nif any(x != 1 for l,x in Q[1]):\n  print(0)\n  return\n\ndp = defaultdict(int)\ndp[0,0] = 3\n\nx_sum = [3]\ny_sum = [3]\ns = 3\n\nfor pk in range(1,N):\n  k = pk+1\n\n  for i,(a,b) in enumerate(zip(x_sum,y_sum)):\n    c = (a+b)%MOD\n    dp[i,pk] = c\n    x_sum[i] += c\n\n  x_sum.append(0)\n  y_sum.append((2*s)%MOD)\n  s *= 3\n  subQ = Q[k]\n\n  for i,j in list(dp.keys()):\n    for l,x in subQ:\n      if x != (l<=i)+(l<=j)+1:\n        c = dp[i,j]\n        x_sum[i] -= c\n        y_sum[j] -= c\n        s -= c\n        del dp[i,j]\n        break\n\n  for i in range(pk):\n    x_sum[i] %= MOD\n    y_sum[i] %= MOD\n  s %= MOD\n\nprint(s)"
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
