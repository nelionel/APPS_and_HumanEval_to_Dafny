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
        _SRC = "# NOT MY CODE\n# https://codeforces.com/contest/919/submission/80857731\n \nfrom types import GeneratorType\n \ndef bootstrap(f, stack=[]):\n    def wrappedfunc(*args, **kwargs):\n        to = f(*args, **kwargs)\n        if stack:\n            return to\n        else:\n            while True:\n                if type(to) is GeneratorType:\n                    stack.append(to)\n                    to = next(to)\n                else:\n                    stack.pop()\n                    if not stack:\n                        return to\n                    to = stack[-1].send(to)\n    return wrappedfunc\n \nimport sys\ninput=sys.stdin.readline\nfrom collections import defaultdict as dd\n'''\ndef iscyclic(g):\n    for i in range(1,n+1):\n        if(\n'''\nn,m=list(map(int,input().split()))\ns=input()\nd=dd(list)\nlol=0\nfor i in range(m):\n    u,v=list(map(int,input().split()))\n    if(u==v):\n        lol=1\n        print(-1)\n        return\n    d[u].append(v)\n'''\nif(iscyclic(d)):\n    lol=1\n    print(-1)\n    return\n'''\nvis=[0]*(n+1)\nrvis=[0]*(n+1)\ncou=[0]\ndp=[dd(int) for i in range(n+1)]\nmx=[0]\nh=[0]\n#print(d)\n@bootstrap\ndef dfs(u):\n    if(h[0]==1):\n        yield\n    vis[u]=1\n    rvis[u]=1\n    for i in d[u]:\n        if(h[0]==1):\n            yield\n        if(vis[i]==0):\n            yield dfs(i)\n            if(h[0]==1):\n                yield            \n        elif(rvis[i]==True):\n            h[0]=1\n            yield\n    rvis[u]=0\n    if(h[0]==1):\n        yield\n    for i in d[u]:\n        for j in dp[i]:\n            dp[u][j]=max(dp[u][j],dp[i][j])\n            mx[0]=max(mx[0],dp[u][j])\n    dp[u][s[u-1]]+=1\n    #print(u,dp[u])\n    mx[0]=max(mx[0],dp[u][s[u-1]])\n    yield\n#print(dp)\nfor i in range(1,n+1):\n    if(vis[i]==0):\n        cou=[0]\n        dfs(i)\nif(h[0]):\n    print(-1)\nelse:\n    print(mx[0])\n"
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
