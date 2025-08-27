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
        _SRC = "from collections import deque\nn = int(input())\ns = input()\ngraph = {}\nfor i in range(n):\n    graph[i] = set()\nrb = set()\nfor i in range(n):\n    for j in range(i + 1, n):\n        if s[i] > s[j]:\n            graph[i].add(j)\n            graph[j].add(i)\n            rb.add((i, j))\n            rb.add((j, i))\ngroup = [0] * n\nused = [0] * n\nfor p in range(n):\n    if not used[p]:\n        used[p] = 1\n        q = deque([p])\n        group[p] = 0\n        while q:\n            v = q.popleft()\n            for u in graph[v]:\n                if not used[u]:\n                    used[u] = 1\n                    q.append(u)\n                    group[u] = 1 - group[v]\ng1, g2 = set(), set()\nfor i in range(n):\n    if group[i] == 0:\n        g1.add(i)\n    else:\n        g2.add(i)\nfor p in g1:\n    for p2 in g1:\n        if (p, p2) in rb:\n            print('NO')\n            return\nfor p in g2:\n    for p2 in g2:\n        if (p, p2) in rb:\n            print('NO')\n            return\nprint('YES')\nfor i in range(n):\n    if i in g1:\n        print('0', end='')\n    else:\n        print('1', end='')"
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
