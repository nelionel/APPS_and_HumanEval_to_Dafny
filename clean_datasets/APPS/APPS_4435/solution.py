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
        _SRC = "from heapq import heappush, heappop\n\nn = int(input())\na = list(map(int, input().split()))\nedge = [[] for _ in range(n)]\nrev = [[] for _ in range(n)]\ninf = 10**9\ncost = [inf]*n\nhq = []\n\nfor i, x in enumerate(a):\n    if i+x < n:\n        edge[i].append(i+x)\n        rev[i+x].append(i)\n        if (a[i] ^ a[i+x]) & 1:\n            cost[i] = 1\n    if i-x >= 0:\n        edge[i].append(i-x)\n        rev[i-x].append(i)\n        if (a[i] ^ a[i-x]) & 1:\n            cost[i] = 1\n\n    if cost[i] == 1:\n        hq.append((1, i))\n\nwhile hq:\n    c, v = heappop(hq)\n    if cost[v] < c:\n        continue\n    c += 1\n    for dest in rev[v]:\n        if cost[dest] > c:\n            cost[dest] = c\n            heappush(hq, (c, dest))\n\nfor i in range(n):\n    if cost[i] == inf:\n        cost[i] = -1\n\nprint(*cost)\n"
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
