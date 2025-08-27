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
        _SRC = "from collections import defaultdict, deque\n\nclass DSU:\n    def __init__(self, n):\n        self.parents = [i for i in range(n)]\n        self.ranks = [0 for i in range(n)]\n\n    def find_parent(self, v):\n        if self.parents[v] == v:\n            return v\n        self.parents[v] = self.find_parent(self.parents[v])\n        return self.parents[v]\n\n    def join_sets(self, u, v):\n        u = self.find_parent(u)\n        v = self.find_parent(v)\n        if u != v:\n            if self.ranks[u] < self.ranks[v]:\n                u, v = v, u\n            self.parents[v] = u\n            if self.ranks[v] == self.ranks[u]:\n                self.ranks[u] += 1\n\nn = int(input())\ndsu = DSU(n)\ncolors = list(map(int, input().split(' ')))\nvertices = []\nfor i in range(n-1):\n    u, v = [int(x)-1 for x in input().split(' ')]\n    if colors[u] == colors[v]:\n        dsu.join_sets(u, v)\n    vertices.append((u,v))\ngraph = defaultdict(list)\nfor u, v in vertices:\n    if colors[u] != colors[v]:\n        u = dsu.find_parent(u)\n        v = dsu.find_parent(v)\n        graph[u].append(v)\n        graph[v].append(u)\n\n\ndef bfs(u):\n    d = dict()\n    d[u] = 0\n    q = deque()\n    q.append(u)\n    while q:\n        u = q.pop()\n        for v in graph[u]:\n            if v not in d:\n                d[v] = d[u] + 1\n                q.append(v)\n    return d\nif graph:\n    v = list(graph.keys())[0]\n    d = bfs(v)\n    u = v\n    for i in d:\n        if d[i] > d[u]:\n            u = i\n    d = bfs(u)\n    w = u\n    for i in d:\n        if d[i] > d[w]:\n            w = i\n    print((d[w]+1)//2)\nelse:\n    print(0)\n"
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
