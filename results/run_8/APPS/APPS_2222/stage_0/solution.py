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
        _SRC = "import sys\nfrom collections import deque\nsys.setrecursionlimit(20000000)\ninput = sys.stdin.readline\nn = int(input())\na = list(map(int,input().split()))\nb = list(map(int,input().split()))\ng = [[] for i in range(n)]\nfor i in range(n-1):\n    g[b[i]-1].append(i+1)\nha = 0\nfor i in range(n):\n    if len(g[i]) == 0:\n        ha += 1\nkyo = [1<<30] * n\ndef dfs(x,y):\n  kyo[x] = y\n  for i in g[x]:\n    que.append([i,y+1])\nque = deque()\nque.append([0,0])\nwhile que:\n    aa,bb = que.popleft()\n    dfs(aa,bb)\nhukai = []\nfor i in range(n):\n  hukai.append([kyo[i],i])\nhukai.sort(key = lambda x:-x[0])\ndp = [1<<30]*n\nfor j,i in hukai:\n    if len(g[i]) == 0:\n        dp[i] = 0\n        continue\n    sita = []\n    for k in g[i]:\n        sita.append(dp[k])\n    if a[i] == 1:\n        dp[i] = min(sita)\n    else:\n        dp[i] = sum(sita)+len(g[i])-1\nans = ha-dp[0]\nprint(ans)"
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
