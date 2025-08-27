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
        _SRC = "from collections import deque\nfrom sys import stdin\n\nn, x = map(int, stdin.readline().split())\nleafs = set(range(n))\ngraph = [[] for i in range(n)]\ncount = [False for i in range(n)]\nfor i in range(n - 1):\n    a, b = map(int, stdin.readline().split())\n    graph[a - 1].append(b - 1)\n    graph[b - 1].append(a - 1)\n    if not count[a - 1]:\n        count[a - 1] = True\n    else:\n        leafs.discard(a - 1)\n    if not count[b - 1]:\n        count[b - 1] = True\n    else:\n        leafs.discard(b - 1)\nqueue = deque()\nway_a = [10 ** 6 for i in range(n)]\nway_b = [10 ** 6 for i in range(n)]\nused = [False for i in range(n)]\nqueue.append([0, 0])\nwhile queue:\n    j = queue.popleft()\n    way_a[j[0]] = min(way_a[j[0]], j[1])\n    for i in graph[j[0]]:\n        if not used[i]:\n            used[i] = True\n            queue.append([i, j[1] + 1])\nqueue.append([x - 1, 0])\nused = [False for i in range(n)]\nwhile queue:\n    j = queue.popleft()\n    way_b[j[0]] = min(way_b[j[0]], j[1])\n    for i in graph[j[0]]:\n        if not used[i]:\n            used[i] = True\n            queue.append([i, j[1] + 1])\nres = way_a[x - 1]\nfor i in leafs:\n    if way_a[i] > way_b[i]:\n        res = max(res, way_a[i])\nprint(res * 2)"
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
