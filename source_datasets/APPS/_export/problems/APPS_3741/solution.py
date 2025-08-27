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
        _SRC = "from collections import deque\nbits = [0] * 64\nn = int(input())\ndata = list([x for x in map(int, input().split()) if x != 0])\nn = len(data)\nif n == 0:\n    print(-1)\n    return\nfor v in data:\n    i = 0\n    while v != 0:\n        bits[i] += v & 1\n        i += 1\n        v >>= 1\nfor i in range(64):\n    if bits[i] > 2:\n        print(3)\n        return\ngraph = [[] for _ in range(n)]\nfor u in range(n):\n    for v in range(u):\n        if (data[u] & data[v]) != 0 and u != v:\n            graph[v].append(u)\n            graph[u].append(v)\n\n\ndef bfs(start):\n    group = [-1] * n\n    depth = [0] + [-1] * (n - 1)\n    for j in range(len(graph[start])):\n        to = graph[start][j]\n        group[to] = j\n        depth[to] = 1\n    bfsQ = deque(graph[start])\n    minlen = 999999999\n    while len(bfsQ) > 0:\n        u = bfsQ[0]\n        bfsQ.popleft()\n        for v in graph[u]:\n            if v == start:\n                if depth[u] < 2:\n                    continue\n                return depth[u] + 1\n            if group[v] == -1:\n                group[v] = group[u]\n                depth[v] = depth[u] + 1\n                bfsQ.append(v)\n            elif group[v] != group[u]:\n                newlen = depth[u] + depth[v] + 1\n                if newlen < minlen:\n                    minlen = newlen\n    return minlen\n\n\nanswer = min(list(map(bfs, list(range(n)))))\nprint(answer if answer <= n else -1)\n"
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
