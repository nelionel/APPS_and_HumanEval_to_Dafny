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
        _SRC = "from collections import defaultdict\n\n\nclass SumDefaultdict(defaultdict):\n\n    def __init__(self, *args, **kwargs) -> None:\n        super().__init__(int, *args, **kwargs)\n        self.mx = max(self.values())\n        self.mx_sum = sum(c for c, v in list(self.items()) if v == self.mx)\n\n    def sumadd(self, map):\n        for bb, val in list(map.items()):\n            if val > 0:\n                self[bb] += val\n                if self[bb] > self.mx:\n                    self.mx = self[bb]\n                    self.mx_sum = bb\n                elif self[bb] == self.mx:\n                    self.mx_sum += bb\n\ndef go():\n    n = int(input())\n    c = list(map(int, input().split()))\n\n    edges = [[] for _ in range(n)]\n    for _ in range(n - 1):\n        a, b = [int(x) - 1 for x in input().split()]\n        edges[a].append(b)\n        edges[b].append(a)\n\n    depth = [0] + [None] * (n - 1)\n    parent = [None] * n\n    que = [0]\n    index = 0\n    while index < len(que):\n        curr = que[index]\n        for b in edges[curr]:\n            if depth[b] is None:\n                depth[b] = depth[curr] + 1\n                parent[b] = curr\n                que.append(b)\n        index += 1\n\n    order = sorted(((depth[i], i) for i in range(n)), reverse=True)\n\n    cols = [SumDefaultdict({c[i]: 1}) for i in range(n)]\n    answer = [0] * n\n    for d, i in order:\n        children = sorted([cols[b] for b in edges[i] if depth[b] > d], key=len, reverse=True)\n        if children:\n            for j in range(1, len(children)):\n                children[0].sumadd(children[j])\n            children[0].sumadd({c[i]: 1})\n            cols[i] = children[0]\n        # max_val = max(cols[i].values())\n        answer[i] = cols[i].mx_sum\n\n    print(' '.join(map(str, answer)))\n\n\ngo()\n"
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
