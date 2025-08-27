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
        _SRC = "import collections\n\nn,m=map(int,input().split())\nm+=2\narr=list(map(int,input().split()))\narr.append(0)\narr.append(n)\narr=sorted(arr)\ng,r=map(int,input().split())\nq=collections.deque()\nq.append((0,0))\ndist=[[0]*(g+1) for _ in range(m+2)]\nchecked=[[0]*(g+1) for _ in range(m+2)]\nchecked[0][0]=1\nans=-1\nwhile len(q)!=0:\n  v,t=q.popleft()\n  if t==0:\n    if n-arr[v]<=g:\n      tmp=dist[v][t]*(g+r)+n-arr[v]\n      if ans==-1 or ans>tmp:\n        ans=tmp\n  if t==g:\n    if checked[v][0]==0:\n      checked[v][0]=1\n      dist[v][0]=dist[v][t]+1\n      q.append((v,0))\n    continue\n  if v!=0:\n    cost=t+arr[v]-arr[v-1]\n    if cost<=g and checked[v-1][cost]==0:\n      checked[v-1][cost]=1\n      dist[v-1][cost]=dist[v][t]\n      q.appendleft((v-1,cost))\n  if v!=m-1:\n    cost=t+arr[v+1]-arr[v]\n    if cost<=g and checked[v+1][cost]==0:\n      checked[v+1][cost]=1\n      dist[v+1][cost]=dist[v][t]\n      q.appendleft((v+1,cost))\nprint(ans)"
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
