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
        _SRC = "from collections import Counter, defaultdict\nimport heapq\nfrom sys import stdin, stdout\nraw_input = stdin.readline\nxrange=range\nn,m,k=list(map(int,input().split()))\nk=min(n-1,k)\np=[0]*(n+1)\nvis = [0]*(n+1)\nd=[[] for i in range(n+1)]\nans=[]\ndp={}\nfor i in range(m):\n    u,v,w=list(map(int,input().split()))\n    d[u].append((v,w))\n    d[v].append((u,w))\n    dp[(u,v)]=i+1\n    dp[(v,u)]=i+1\nq=[(0,1,1)]\nc=0\nwhile q:\n    wt,x,par=heapq.heappop(q)\n    if vis[x]:\n        continue\n    vis[x]=1\n    c+=1\n    if par!=x:\n        \n        ans.append(str(dp[(par,x)]))\n    if c>k:\n        break\n    \n    for i,w in d[x]:\n        if not vis[i]:\n            heapq.heappush(q,(wt+w,i,x))\nprint(len(ans))\nprint(' '.join(ans))\n"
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
