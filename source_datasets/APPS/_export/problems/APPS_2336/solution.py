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
        _SRC = "n, k, q = list(map(int, input().split()))\nrecipe_in = []\nfor i in range(n):\n    l, r = list(map(int, input().split()))\n    recipe_in.append((l, r))\n\nquery_in = []\nfor i in range(q):\n    l, r = list(map(int, input().split()))\n    query_in.append((l, r))\n\nMAX = 200000 + 10\nrecipes = [0 for i in range(MAX)]\nfor recipe in recipe_in:\n    l, r = recipe\n    recipes[l] += 1\n    recipes[r + 1] -= 1\nfor i in range(1, MAX):\n    recipes[i] += recipes[i - 1]\n\ncnts = [0 for i in range(MAX)]\nfor i in range(MAX):\n    if recipes[i] >= k:\n        cnts[i] += 1\nfor i in range(1, MAX):\n    cnts[i] += cnts[i - 1]\n\nfor query in query_in:\n    l, r = query\n    ans = cnts[r] - cnts[l - 1]\n    print(ans)\n"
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
