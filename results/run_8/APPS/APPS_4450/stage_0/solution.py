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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,m,k=list(map(int,input().split()))\nEDGE=[list(map(int,input().split())) for i in range(m)]\n\nEDGE.sort(key=lambda x:x[2])\nEDGE=EDGE[:k]\n\nCOST_vertex=[[] for i in range(n+1)]\nfor a,b,c in EDGE:\n    COST_vertex[a].append((b,c))\n    COST_vertex[b].append((a,c))\n\nfor i in range(min(m,k)):\n    x,y,c=EDGE[i]\n    EDGE[i]=(c,x,y)\n\n\nUSED_SET=set()\n\nANS=[-1<<50]*k\n\nimport heapq\n\nwhile EDGE:\n    c,x,y = heapq.heappop(EDGE)\n\n    if (x,y) in  USED_SET or c>=-ANS[0]:\n        continue\n\n    else:\n        heapq.heappop(ANS)\n        heapq.heappush(ANS,-c)\n        USED_SET.add((x,y))\n        USED_SET.add((y,x))\n\n    for to,cost in COST_vertex[x]:\n        if to!=y and not((y,to) in USED_SET) and c+cost<-ANS[0]:\n            heapq.heappush(EDGE,(c+cost,y,to))\n            #USED_SET.add((y,to))\n            #USED_SET.add((to,y))\n\n    for to,cost in COST_vertex[y]:\n        if to!=x and not((x,to) in USED_SET) and c+cost<-ANS[0]:\n            heapq.heappush(EDGE,(c+cost,x,to))\n            #USED_SET.add((x,to))\n            #USED_SET.add((to,x))\n\nprint(-ANS[0])\n            \n"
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
