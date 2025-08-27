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
        _SRC = "# -*- coding:utf-8 -*-\n\n\"\"\"\n\ncreated by shuangquan.huang at 1/20/20\n\n\"\"\"\n\nimport collections\nimport time\nimport os\nimport sys\nimport bisect\nimport heapq\nfrom typing import List\n\n\ndef solve(N, M, T, edges):\n    g = collections.defaultdict(list)\n    for u, v, t in edges:\n        g[u].append((v, t))\n    \n    dp = [[T+1 for _ in range(N+1)] for _ in range(N + 1)]\n    pre = [[0 for _ in range(N+1)] for _ in range(N + 1)]\n    dp[1][1] = 0\n    pre[1][1] = 0\n    # q = [(0, 0, -1, 1)]\n    # heapq.heapify(q)\n    # while q:\n    #     _, pcost, pdist, pcity = heapq.heappop(q)\n    #     pdist = -pdist\n    #     if pcost > dp[pcity][pdist]:\n    #         continue\n    #     for dest, ncost in g[pcity]:\n    #         cost = pcost + ncost\n    #         dist = pdist + 1\n    #         if cost <= T and dp[dest][dist] > cost:\n    #             dp[dest][dist] = cost\n    #             pre[dest][dist] = pcity\n    #             heapq.heappush(q, (cost/dist, cost, -dist, dest))\n    \n    q = [(1, 1, 0)]\n    while q:\n        nq = []\n        for city, dist, pcost in q:\n            dist += 1\n            for dest, ncost in g[city]:\n                cost = pcost + ncost\n                if cost <= T and dp[dest][dist] > cost:\n                    dp[dest][dist] = cost\n                    pre[dest][dist] = city\n                    nq.append((dest, dist, cost))\n        q = nq\n    \n    # print(dp[N])\n    ans = max([i for i in range(N, -1, -1) if dp[N][i] <= T])\n    print(ans)\n    \n    path = []\n    k = N\n    l = ans\n    while k:\n        path.append(k)\n        k = pre[k][l]\n        l -= 1\n    \n    print(' '.join(map(str, path[::-1])))\n\n\nN, M, T = map(int, input().split())\nedges = []\nfor i in range(M):\n    u, v, t = map(int, input().split())\n    edges.append((u, v, t))\n\nsolve(N, M, T, edges)"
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
