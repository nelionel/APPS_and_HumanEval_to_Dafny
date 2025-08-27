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
        _SRC = "import sys\nfrom math import ceil\n\nn, m, k = list(map(int, sys.stdin.readline().split()))\nplaces = [True for _ in range(n)]\nfor x in map(int, sys.stdin.readline().split()):\n    places[x] = False\ncosts = list(map(int, sys.stdin.readline().split()))\nif not places[0]:\n    print(-1)\n    return\n\nprev = [i for i in range(n)]\nlast = 0\nfor i in range(n):\n    if places[i]:\n        last = i\n    prev[i] = last\n\nbest_cost = float('inf')\nfor lamp in range(k, 0, -1):\n    min_cost = ceil(n/lamp) * costs[lamp-1]\n    if min_cost >= best_cost:\n        continue\n\n    # try this shit\n    cost = costs[lamp-1]\n    reach = lamp\n    fail = False\n\n    while reach < n:\n        if prev[reach] + lamp <= reach:\n            fail = True\n            break\n        reach = prev[reach] + lamp\n        cost += costs[lamp - 1]\n\n        if cost + (ceil((n - reach)/lamp) * costs[lamp-1]) >= best_cost:\n            fail = True\n            break\n\n    if not fail:\n        best_cost = min(best_cost, cost)\n\nprint(best_cost if best_cost != float('inf') else -1)\n"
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
