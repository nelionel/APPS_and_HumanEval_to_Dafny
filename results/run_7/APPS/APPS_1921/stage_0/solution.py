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
        _SRC = "import sys\nimport heapq, functools, collections\nimport math, random\nfrom collections import Counter, defaultdict\n\n# available on Google, not available on Codeforces\n# import numpy as np\n# import scipy\n\nimport heapq as hq\nimport math\n\ndef dijkstra(G, s):\n    n = len(G)\n    visited = [False]*n\n    weights = [math.inf]*n\n    path = [None]*n\n    queue = []\n    weights[s] = 0\n    hq.heappush(queue, (0, s))\n    while len(queue) > 0:\n        g, u = hq.heappop(queue)\n        visited[u] = True\n        for v, w in G[u]:\n            if not visited[v]:\n                f = g + w\n                if f < weights[v]:\n                    weights[v] = f\n                    path[v] = u\n                    hq.heappush(queue, (f, v))\n    return path, weights\n\n\ndef solve(grid,sx,sy,ex,ey):  # fix inputs here\n    console(\"----- solving ------\")\n    # console(grid,sx,sy,ex,ey)\n\n    minres = abs(sx-ex) + abs(sy-ey)\n    console(minres)\n    if grid == []:\n        return minres\n\n    d = defaultdict(list)\n    grid = [(i,x,y) for i,(x,y) in enumerate(grid)]\n\n    # x-order\n    grid = sorted(grid, key=lambda x: x[1])\n    for (i1,x1,y1),(i2,x2,y2) in zip(grid, grid[1:]):\n        d[i1].append((i2,x2-x1))\n        d[i2].append((i1,x2-x1))\n\n    grid = sorted(grid, key=lambda x: x[2])\n    for (i1,x1,y1),(i2,x2,y2) in zip(grid, grid[1:]):\n        d[i1].append((i2,y2-y1))\n        d[i2].append((i1,y2-y1))\n\n    for i,x,y in grid:\n        # start to x-axis\n        d[-2].append((i,abs(x-sx)))\n\n        # start to y-axis\n        d[-2].append((i,abs(y-sy)))\n\n        # point to destination\n        d[i].append((-1, abs(x-ex) + abs(y-ey)))\n\n    d[-1] = []\n    console(list(d.keys()))\n\n    idxs = {k:i for i,k in enumerate(d.keys())}\n    G = [[] for _ in range(len(idxs))]\n\n    for e,vrr in list(d.items()):\n        for v,cost in vrr:\n            G[idxs[e]].append((idxs[v],cost))\n    # console(G)\n\n    _,costs = dijkstra(G, idxs[-2])\n    \n\n    res = costs[idxs[-1]]\n\n    return min(minres, res)\n\n\ndef console(*args):  # the judge will not read these print statement\n    # print('\\033[36m', *args, '\\033[0m', file=sys.stderr)\n    return\n\n# fast read all\ninp = sys.stdin.readlines()\nfor case_num in [1]:\n    # read line as a string\n    # strr = input()\n\n    # read line as an integer\n    # k = int(input())\n    \n    # read one line and parse each word as a string\n    # lst = input().split()\n\n    # read one line and parse each word as an integer\n    _, nrows = list(map(int,inp[0].split()))\n    sx,sy,ex,ey = list(map(int,inp[1].split()))\n\n    currow = 2\n    # read matrix and parse as integers (after reading read nrows)\n    # lst = list(map(int,input().split()))\n    # nrows = lst[0]  # index containing information, please change\n    grid = []\n    for _ in range(nrows):\n        grid.append(list(map(int,inp[currow].split())))\n        currow += 1\n\n    res = solve(grid,sx,sy,ex,ey)  # please change\n    \n    # Google - case number required\n    # print(\"Case #{}: {}\".format(case_num+1, res))\n\n    # Codeforces - no case number required\n    print(res)\n"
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
