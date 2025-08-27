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
        _SRC = "import sys\nimport collections\n\nn, m = list(map(int, input().split()))\n\nr = tuple(map(int, input().split()))\n\ncontrols = [tuple(map(int, input().split()))[1:] for i in range(m)]\n\n\nclass DSU:\n\n    def __init__(self):\n        self.parent = None\n        self.has_zero = False\n        self.has_one = False\n        self.size = 1\n        self.doors = []\n\n    def get_root(self):\n        if self.parent is None:\n            return self\n        self.parent = self.parent.get_root()\n        return self.parent\n\n    def unite(self, s):\n        r1 = self.get_root()\n        r2 = s.get_root()\n\n        if r1 is r2:\n            return r1\n\n        if r1.size < r2.size:\n            r1, r2 = r2, r1\n\n        r2.parent = r1\n        r1.size += r2.size\n        r1.has_zero = r1.has_zero or r2.has_zero\n        r1.has_one = r1.has_one or r2.has_one\n\n        return r1\n\ndoor_dsus = [[] for i in range(n)]\nfor doors in controls:\n    n = DSU()\n    for door in doors:\n        n.doors.append(door - 1)\n\n        door_dsus[door - 1].append(n)\n        if r[door - 1]:\n            n.has_one = True\n        if not r[door - 1]:\n            n.has_zero = True\n\nfor door, is_open in enumerate(r):\n    n1, n2 = door_dsus[door]\n\n    if is_open:\n         n1.unite(n2)\n\nG = {}\nfor door, is_open in enumerate(r):\n    if is_open:\n        continue\n\n    n1, n2 = door_dsus[door]\n    if n1.get_root() is n2.get_root():\n        print(\"NO\")\n        return\n\n    G.setdefault(n1.get_root(), set()).add(n2.get_root())\n    G.setdefault(n2.get_root(), set()).add(n1.get_root())\n\ncolor = {}\n\nfor v in list(G.keys()):\n    if v in color:\n        continue\n\n    color[v] = False\n    q = collections.deque([v])\n    while q:\n        v = q.popleft()\n        c = color[v]\n        for adj_v in G[v]:\n            if adj_v in color:\n                if color[adj_v] != (not c):\n                    print(\"NO\")\n                    return\n            else:\n                color[adj_v] = not c\n                q.append(adj_v)\n\nprint(\"YES\")\n"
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
