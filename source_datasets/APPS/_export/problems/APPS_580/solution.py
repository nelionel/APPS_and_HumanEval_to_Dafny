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
        _SRC = "from heapq import *\nimport sys\n\nMOD = 1000000181\n\ndef addM(a,b):\n    return (a+b)%MOD\ndef mulM(a,b):\n    return (a*b)%MOD\n\ndef dijk(adj,n,s):\n    dist = [10**18]*n\n    ways = [0]*n\n    frontier = []\n    dist[s] = 0\n    ways[s] = 1\n    heappush(frontier,(0,s))\n    while (len(frontier)>0):\n        x = heappop(frontier)\n        if x[0]!=dist[x[1]]:\n            continue\n        x = x[1]\n        for (i,l) in adj[x]:\n            if dist[x]+l<dist[i]:\n                dist[i] = dist[x]+l\n                ways[i] = ways[x]\n                heappush(frontier,(dist[i],i))\n            elif dist[x]+l==dist[i]:\n                ways[i] = addM(ways[i],ways[x])\n    return (dist,ways)\n\nn,m,s,t = map(int,sys.stdin.readline().split())\ns-=1\nt-=1\nadj = [[] for i in range(n)]\njda = [[] for i in range(n)]\nedges = []\n\nfor i in range(m):\n    a,b,l = map(int,sys.stdin.readline().split())\n    a-=1\n    b-=1\n    adj[a].append((b,l))\n    jda[b].append((a,l))\n    edges.append((a,b,l))\n\none = dijk(adj,n,s)\ntwo = dijk(jda,n,t)\n\nfor i in edges:\n    if one[0][i[0]]+i[2]+two[0][i[1]]==one[0][t] and mulM(one[1][i[0]],two[1][i[1]])==one[1][t]:\n        sys.stdout.write(\"YES\\n\")\n    else:\n        x = one[0][t]-1-one[0][i[0]]-two[0][i[1]]\n        if x<=0:\n            sys.stdout.write(\"NO\\n\")\n        else:\n            sys.stdout.write(\"CAN \"+str(i[2]-x)+\"\\n\")"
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
