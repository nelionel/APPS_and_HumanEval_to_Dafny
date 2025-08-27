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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,m=list(map(int,input().split()))\nA=list(map(int,input().split()))\nC=list(map(int,input().split()))\nP=list(map(int,input().split()))\n\nDP=[[-1<<30]*(n+1) for i in range(5001)]\n# DP[k][cnt] = A\u306emax\u304ck\u3067, \u305d\u3046\u3044\u3046\u4eba\u9593\u304ccnt\u4eba\u3044\u308b\u3068\u304d\u306eprofit\u306e\u6700\u5927\u5024\n\nfor i in range(5001):\n    DP[i][0]=0\n\nfor i in range(n-1,-1,-1):\n    a,c = A[i]-1,C[i]\n\n    for j in range(n,-1,-1):\n        if DP[a][j]==-1<<30:\n            continue\n        \n        if DP[a][j] - c + P[a] > DP[a][j+1]:\n            DP[a][j+1] = DP[a][j] - c + P[a]\n\n            x, w=a, j+1\n            while x+1<n+m:\n                if DP[x+1][w//2] < DP[x][w] + w//2 * P[x+1]:\n                    DP[x+1][w//2] = DP[x][w] + w//2 * P[x+1]\n\n                    x,w=x+1,w//2\n                else:\n                    break\n\nANS=0\nfor i in range(5001):\n    ANS=max(ANS,DP[i][0],DP[i][1])\n\nprint(ANS)\n\n\n                    \n                \n\n        \n\n    \n\n\n\n    \n\n"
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
