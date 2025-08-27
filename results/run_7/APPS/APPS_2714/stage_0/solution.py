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
        _SRC = "mod=998244353\nimport sys\ninput = sys.stdin.readline\nfrom collections import deque\nfrom collections import Counter\n\n\ndef calc(s,a):\n    return (pow(2,s,mod)+pow(2,a-s,mod))%mod\n\n \ndef find(x):\n    while Group[x] != x:\n        x=Group[x]\n    return x\n\ndef Union(x,y):\n    if find(x) != find(y):\n        Group[find(y)]=Group[find(x)]=min(find(y),find(x))\n\n\n\ntestcase=int(input())\nfor test in range(testcase):\n    n,m=list(map(int,input().split()))\n    EDGE=[list(map(int,input().split())) for i in range(m)]\n    EDGELIST=[[] for j in range(n+1)]\n    ANS=1\n\n\n    Group=[j for j in range(n+1)]\n\n    for a,b in EDGE:\n        Union(a,b)\n        EDGELIST[a].append(b)\n        EDGELIST[b].append(a)\n\n    testing=[None]*(n+1)\n    flag=1\n\n    for i in range(1,n+1):\n        if testing[i]!=None:\n            continue\n\n        score=1\n        allscore=1\n\n        testing[i]=1\n        QUE = deque([i])\n        while QUE:\n            x=QUE.pop()\n            for to in EDGELIST[x]:\n                if testing[to]==-testing[x]:\n                    continue\n                if testing[to]==testing[x]:\n                    flag=0\n                    break\n                testing[to]=-testing[x]\n                if testing[to]==1:\n                    score+=1\n                allscore+=1\n                QUE.append(to)\n                \n            if flag==0:\n                break\n        if flag==0:\n            break\n        #print(score,allscore)\n        ANS=ANS*calc(score,allscore)%mod\n    if flag==0:\n        print(0)\n        continue\n\n    print(ANS)\n"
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
