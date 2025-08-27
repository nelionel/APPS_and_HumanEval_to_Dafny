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
        _SRC = "from collections import deque\n \n \nclass Dinic:\n    def __init__(self, n: int):\n        \"\"\"\u9802\u70b9\u6570\u3092n\u3068\u3059\u308b\"\"\"\n        self.INF = float(\"inf\")\n        self.n = n\n        self.graph = [[] for _ in range(n)]\n \n    def add_edge(self, _from: int, to: int, capacity: int):\n        \"\"\"\u6b8b\u4f59\u30b0\u30e9\u30d5\u3092\u69cb\u7bc9\n        1. _from\u304b\u3089to\u3078\u5411\u304b\u3046\u5bb9\u91cfcapacity\u306e\u8fba\u3092\u30b0\u30e9\u30d5\u306b\u8ffd\u52a0\u3059\u308b\n        2. to\u304b\u3089_from\u3078\u5411\u304b\u3046\u5bb9\u91cf0\u306e\u8fba\u3092\u30b0\u30e9\u30d5\u306b\u8ffd\u52a0\u3059\u308b\n        \"\"\"\n        forward = [to, capacity, None]\n        forward[2] = backward = [_from, 0, forward]\n        self.graph[_from].append(forward)\n        self.graph[to].append(backward)\n \n    def bfs(self, s: int, t: int):\n        \"\"\"capacity\u304c\u6b63\u306e\u8fba\u306e\u307f\u3092\u901a\u3063\u3066s\u304b\u3089t\u306b\u79fb\u52d5\u53ef\u80fd\u304b\u3069\u3046\u304bBFS\u3067\u63a2\u7d22\n        level: s\u304b\u3089\u306e\u6700\u77ed\u8def\u306e\u9577\u3055\n        \"\"\"\n        self.level = [-1] * self.n\n        q = deque([s])\n        self.level[s] = 0\n        while q:\n            _from = q.popleft()\n            for to, capacity, _ in self.graph[_from]:\n                if capacity > 0 and self.level[to] < 0:\n                    self.level[to] = self.level[_from] + 1\n                    q.append(to)\n \n    def dfs(self, _from: int, t: int, f: int) -> int:\n        \"\"\"\u6d41\u91cf\u304c\u5897\u52a0\u3059\u308b\u30d1\u30b9\u3092DFS\u3067\u63a2\u7d22\n        BFS\u306b\u3088\u3063\u3066\u4f5c\u3089\u308c\u305f\u6700\u77ed\u8def\u306b\u5f93\u3063\u3066f\u3092\u66f4\u65b0\u3059\u308b\n        \"\"\"\n        if _from == t:\n            return f\n        for edge in self.itr[_from]:\n            to, capacity, reverse_edge = edge\n            if capacity > 0 and self.level[_from] < self.level[to]:\n                d = self.dfs(to, t, min(f, capacity))\n                if d > 0:\n                    edge[1] -= d\n                    reverse_edge[1] += d\n                    return d\n        return 0\n \n    def max_flow(self, s: int, t: int):\n        \"\"\"s-t\u30d1\u30b9\u4e0a\u306e\u6700\u5927\u6d41\u3092\u6c42\u3081\u308b\n        \u8a08\u7b97\u91cf: O(|E||V|^2)\n        \"\"\"\n        flow = 0\n        while True:\n            self.bfs(s, t)\n            if self.level[t] < 0:\n                break\n            self.itr = list(map(iter, self.graph))\n            f = self.dfs(s, t, self.INF)\n            while f > 0:\n                flow += f\n                f = self.dfs(s, t, self.INF)\n        return flow\n\nn = int(input())\na = list(map(int, input().split()))\n\ndinic = Dinic(n + 2)\ns = 0\nt = n + 1\n_sum = 0\nfor i in range(0, n):\n    if a[i] > 0:\n        dinic.add_edge(s, i+1, 0)\n        dinic.add_edge(i+1, t, a[i])\n        _sum += a[i]\n    elif a[i] < 0:\n        dinic.add_edge(s, i+1, -a[i])\n        dinic.add_edge(i+1, t, 0)\n    else:\n        dinic.add_edge(s, i+1, 0)\n        dinic.add_edge(i+1, t, 0)\n\nfor i in range(n):\n    num = i+1\n    next_num = 2 * num\n    while next_num <= n:\n        dinic.add_edge(num, next_num, 10**18)\n        next_num += num\n\nprint(_sum - dinic.max_flow(s, t))"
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
