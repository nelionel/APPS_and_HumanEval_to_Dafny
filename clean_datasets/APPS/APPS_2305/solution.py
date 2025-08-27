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
        _SRC = "import sys\nfrom collections import defaultdict\n\n# \u518d\u5e30\u5236\u9650\u3092\u7de9\u548c\u3059\u308b\u304a\u307e\u3058\u306a\u3044\nsys.setrecursionlimit(10**6)\n\ndef sum(n):return n*(n+1)//2\n\n# \u90e8\u5206\u6728\u306e\u30b5\u30a4\u30ba\u3068\u3001\u300c\u8272i\u3092\u5c01\u9396\u3057\u305f\u3068\u304d\u306b\u5230\u9054\u3067\u304d\u306a\u3044\u9802\u70b9\u306e\u500b\u6570\u300d\u3092\u6301\u3064\u8f9e\u66f8\u3092\u8fd4\u3059\ndef dfs(v,p):\n    ret=defaultdict(int)\n    size=1\n    for vv in g[v]:\n        if vv==p:\n            continue\n        ss,d=dfs(vv,v)\n        size+=ss\n        ans[c[v]]+=sum(ss-d[c[v]])\n        \n        # \u30de\u30fc\u30b8\u30c6\u30af\n        if len(ret)<len(d):\n            ret,d=d,ret\n        for vvv in d:\n            ret[vvv]+=d[vvv]\n    ret[c[v]]=size\n    return size,ret\n\nn=int(input())\nc=list(map(int,input().split()))\ng=[[] for _ in range(n+1)]\nans=[0]*(n+1)\nfor _ in range(n-1):\n    s,t=list(map(int, input().split()))\n    s-=1\n    t-=1\n    g[s].append(t)\n    g[t].append(s)\n_,ret=dfs(0,-1)\nfor i in range(1,n+1):\n    print((sum(n)-ans[i]-sum(n-ret[i])))\n"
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
