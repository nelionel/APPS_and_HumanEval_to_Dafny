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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn = int(input())\n\ndef MakeSet(x):\n     x.parent = x\n     x.rank   = 0\n\ndef Union(x, y):\n     xRoot = Find(x)\n     yRoot = Find(y)\n     if xRoot.rank > yRoot.rank:\n         yRoot.parent = xRoot\n     elif xRoot.rank < yRoot.rank:\n         xRoot.parent = yRoot\n     elif xRoot != yRoot:\n         yRoot.parent = xRoot\n         xRoot.rank = xRoot.rank + 1\n\ndef Find(x):\n     if x.parent == x:\n        return x\n     else:\n        x.parent = Find(x.parent)\n        return x.parent\n\nclass Node:\n    def __init__ (self, label):\n        self.label = label\n    def __str__(self):\n        return self.label\n\nused = [0] * 26\nnodes = [Node(ch) for ch in range(26)]\n[MakeSet(node) for node in nodes] \n  \nfor _ in range(n):\n    s = input().strip()\n    prev = -1\n    for c in s:\n        val = ord(c) - 97\n        used[val] = 1\n        if prev != -1:\n            Union(nodes[prev], nodes[val])\n        prev = val\n\nouts = [0] * 26\nfor node in nodes:\n    outs[Find(node).label] += 1\n\ncount = 0\nfor val in outs:\n    if val != 0:\n        count += 1\n\nprint(count + sum(used) - 26)\n        \n"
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
