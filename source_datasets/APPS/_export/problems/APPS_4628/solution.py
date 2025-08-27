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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nimport heapq\n\ndef dijkstra(n, s, edges):\n    hq = [(0, s)]\n    cost = [float('inf')] * n\n    cost[s] = 0\n    while hq:\n        c, v = heapq.heappop(hq)\n        if c > cost[v]:\n            continue\n        for d, u in edges[v]:\n            tmp = d + cost[v]\n            if tmp < cost[u]:\n                cost[u] = tmp\n                heapq.heappush(hq, (tmp, u))\n    return cost\n\ndef main():\n    n, m, k = map(int, input().split())\n\n    edges = [[] for _ in range(n)]\n    xy = []\n    for _ in range(m):\n        x, y, t = map(int,input().split())\n        x -= 1\n        y -= 1\n        edges[x].append((t, y))\n        edges[y].append((t, x))\n        xy.append((x, y))\n    \n    dist = [[] for _ in range(n)]\n    for i in range(n):\n        dist[i] = dijkstra(n, i, edges)\n        \n    ab = [list(map(int, input().split())) for _ in range(k)]\n    ans = 10 ** 20\n    for x, y in xy:\n        tmp = 0\n        for a, b in ab:\n            a -= 1\n            b -= 1\n            tmp += min(dist[a][b], dist[a][x] + dist[b][y], dist[a][y] + dist[b][x])\n        ans = min(ans, tmp)\n    print(ans)\n    \nmain()"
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
