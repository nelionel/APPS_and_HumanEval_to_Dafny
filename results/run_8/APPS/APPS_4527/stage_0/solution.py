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
        _SRC = "import sys\nfrom collections import deque\n\ninput=sys.stdin.readline\n\nt=1\nt=int(input())\nfor _ in range(t):\n    n=int(input())\n    val=set([0,2*10**5+1])\n    seg=[(0,2*10**5+1)]\n    for i in range(n):\n        l,r=list(map(int,input().split()))\n        val.add(l)\n        val.add(r)\n        seg.append((l,r))\n    val=list(val)\n    val.sort()\n    comp={i:e+1 for e,i in enumerate(val)}\n    for i in range(n+1):\n        l,r=seg[i]\n        seg[i]=(comp[l],comp[r])\n\n    deg=[0]*(n+1)\n    out=[[] for i in range(n+1)]\n    for i in range(n+1):\n        for j in range(i+1,n+1):\n            l,r=seg[i]\n            L,R=seg[j]\n            if L<=l and r<=R:\n                out[j].append(i)\n                deg[i]+=1\n            elif l<=L and R<=r:\n                out[i].append(j)\n                deg[j]+=1\n\n    ans=[0]\n    deq=deque(ans)\n\n    while deq:\n        v=deq.popleft()\n        for nv in out[v]:\n            deg[nv]-=1\n            if deg[nv]==0:\n                deq.append(nv)\n                ans.append(nv)\n\n    dp=[0]*(n+1)\n\n    def solve(v):\n        query=[[] for i in range(2*n+3)]\n        for nv in out[v]:\n            l,r=seg[nv]\n            query[r].append((l,dp[nv]))\n        subdp=[0]*(2*n+3)\n        for i in range(1,2*n+3):\n            res=subdp[i-1]\n            for l,val in query[i]:\n                test=subdp[l-1]+val\n                res=max(test,res)\n            subdp[i]=res\n\n        dp[v]=subdp[-1]+1\n\n    for v in ans[::-1]:\n        solve(v)\n\n    print(dp[0]-1)\n"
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
