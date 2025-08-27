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
        _SRC = "from collections import defaultdict\nn, flower, bee = list(map(int, input().split()))\nroads = {}\nfor _ in range(n-1):\n    x, y = list(map(int, input().split()))\n    if x not in roads:\n        roads[x] = [y]\n    else:\n        roads[x].append(y)\n    if y not in roads:\n        roads[y] = [x]\n    else:\n        roads[y].append(x)\nflowers = defaultdict(int)\n\ndef dfs(bee, flower):\n    q = []\n    visited = set()\n    visited.add(flower)\n    last = -1\n    for y in roads[flower]:\n        if y == bee:\n            last = y\n            continue\n        q.append([y, y])\n    while q:\n        now = q.pop()\n        visited.add(now[0])\n        flowers[now[1]] += 1\n        for y in roads[now[0]]:\n            if y not in visited:\n                if y == bee:\n                    last = now[1]\n                    continue\n                q.append([y, now[1]])\n    return last\nrem = dfs(bee, flower)\nflower_total = sum(flowers.values())+1\nprint(n*(n-1)-(flower_total - flowers[rem])*(n-(flower_total)))"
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
