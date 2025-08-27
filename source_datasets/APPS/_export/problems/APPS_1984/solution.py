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
        _SRC = "def put():\n    return list(map(int, input().split()))\ndef diff(x,y):\n    ans = 0\n    for i in range(n*m):\n        if s[x][i]!= s[y][i]:\n            ans+=1\n    return ans\ndef find(i):\n    if i==p[i]:\n        return i\n    p[i] = find(p[i])\n    return p[i]\ndef union(i,j):\n    if rank[i]>rank[j]:\n        i,j = j,i\n    elif rank[i]==rank[j]:\n        rank[j]+=1\n    p[i]= j\ndef dfs(i,p):\n    if i!=0:\n        print(i,p)\n    for j in tree[i]:\n        if j!=p:\n            dfs(j,i)\n\nn,m,k,w = put()\ns = ['']*k \nfor i in range(k):\n    for j in range(n):\n        s[i]+=input()\nedge = []\nk+=1\nrank = [0]*(k)\np = list(range(k))\ncost = 0\ntree = [[] for i in range(k)]\n\nfor i in range(k):\n    for j in range(i+1,k):\n        if i==0:\n            z=n*m\n        else:\n            z = diff(i-1,j-1)*w\n        edge.append((z,i,j))\n\nedge.sort()\nfor z,i,j in edge:\n    u = find(i)\n    v = find(j)\n    if u!=v:\n        union(u,v)\n        cost+= z\n        tree[i].append(j)\n        tree[j].append(i)\n\nprint(cost)\ndfs(0,-1)\n"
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
