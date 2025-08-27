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
        _SRC = "import math,string,itertools,fractions,heapq,collections,re,array,bisect\nfrom itertools import chain, dropwhile, permutations, combinations\nfrom collections import defaultdict\n\ndef VI(): return list(map(int,input().split()))\ndef I(): return int(input())\ndef LIST(n,m=None): return [0]*n if m is None else [[0]*m for i in range(n)]\ndef ELIST(n): return [[] for i in range(n)]\ndef MI(n=None,m=None): # input matrix of integers\n    if n is None: n,m = VI()\n    arr = LIST(n)\n    for i in range(n): arr[i] = VI()\n    return arr\ndef MS(n=None,m=None): # input matrix of strings\n    if n is None: n,m = VI()\n    arr = LIST(n)\n    for i in range(n): arr[i] = input()\n    return arr\ndef MIT(n=None,m=None): # input transposed matrix/array of integers\n    if n is None: n,m = VI()\n    # a = MI(n,m)\n    arr = LIST(m,n)\n    for i in range(n):\n        v = VI()\n        for j in range(m):\n            arr[j][i] = v[j]\n    # for i,l in enumerate(a):\n    #     for j,x in enumerate(l):\n    #         arr[j][i] = x\n    return arr\n\n\n\n\ndef run2(n,m,u,v,w,x):\n    # correct, but time limit exceeded.\n    g = ELIST(n+1) # list of vertices; Adjacency list\n    for i in range(m):\n        g[u[i]].append((v[i],w[i],i+1))\n        g[v[i]].append((u[i],w[i],i+1))\n    # index priority queue with deque and priorities\n    pq = []\n    marked = [False] * (n+1)\n    pq.append((0,0,x,0))\n    sg = []\n    wmax = -w[-1] # to fix the issue that start doesn't have edge weight\n    while len(pq)!=0:\n        wi,lw,i,ei = heapq.heappop(pq)\n        if not marked[i]:\n            marked[i] = True\n            sg.append(ei)\n            wmax += w[ei-1]\n            #print(i,wi,ei, wmax)\n            for j,wj,ej in g[i]:\n                if not marked[j]:\n                    heapq.heappush(pq, (wi+wj,wj,j,ej))\n    sg = sg[1:]\n    print(wmax)\n    for i in sg:\n        print(i,end=\" \")\n    print()\ndef main2(info=0):\n    n,m = VI()\n    u,v,w = MIT(m,3)\n    x = I()\n    run(n,m,u,v,w,x)\n\n\ndef run(n,m,g,x):\n    pq = [(0,0,x,0)]\n    marked = [False] * (n+1)\n    sg = []\n    wtot = 0\n    while len(pq)!=0:\n        wi,lw,i,ei = heapq.heappop(pq)\n        if not marked[i]:\n            marked[i] = True\n            sg.append(str(ei))\n            wtot += lw\n            for j,wj,ej in g[i]:\n                if not marked[j]:\n                    heapq.heappush(pq, (wi+wj,wj,j,ej))\n    print(wtot)\n    print(\" \".join(sg[1:]))\ndef main(info=0):\n    n,m = VI()\n    g = ELIST(n+1)\n    for i in range(m):\n        u,v,w = VI()\n        g[u].append((v,w,i+1))\n        g[v].append((u,w,i+1))\n    x = I()\n    run(n,m,g,x)\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
