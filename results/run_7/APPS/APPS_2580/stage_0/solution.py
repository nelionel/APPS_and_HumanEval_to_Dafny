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
        _SRC = "import sys\nfrom collections import deque\n\ninput=sys.stdin.readline\n\nfor _ in range(int(input())):\n    n=int(input())\n    edge=[[] for i in range(n)]\n    for i in range(n-1):\n        u,v=list(map(int,input().split()))\n        edge[u-1].append(v-1)\n        edge[v-1].append(u-1)\n    m=int(input())\n    p=list(map(int,input().split()))\n\n    size=[1 for i in range(n)]\n    parent=[-1 for i in range(n)]\n    res=[]\n    deq=deque([(0,-1)])\n    while deq:\n        v,pv=deq.popleft()\n        res.append(v)\n        for nv in edge[v]:\n            if nv!=pv:\n                parent[nv]=v\n                deq.append((nv,v))\n\n    res=res[::-1]\n    for v in res:\n        for nv in edge[v]:\n            if nv!=parent[v]:\n                size[v]+=size[nv]\n\n    coef=[]\n    for v in res:\n        for nv in edge[v]:\n            if nv!=parent[v]:\n                c=size[nv]*(n-size[nv])\n                coef.append(c)\n    mod=10**9+7\n    #print(coef)\n    #print(p)\n    #print(size)\n    if m<n-1:\n        res=0\n        coef.sort(reverse=True)\n        p.sort(reverse=True)\n        for i in range(m):\n            res+=coef[i]*p[i]\n            res%=mod\n        for i in range(m,n-1):\n            res+=coef[i]\n            res%=mod\n        print(res)\n    else:\n        res=0\n        coef.sort()\n        p.sort()\n        for i in range(n-2):\n            res+=coef[i]*p[i]\n            res%=mod\n        tmp=coef[-1]\n        for i in range(n-2,m):\n            tmp*=p[i]\n            tmp%=mod\n        res=(res+tmp)%mod\n        print(res)\n"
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
