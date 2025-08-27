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
        _SRC = "from collections import defaultdict\nimport itertools\nn, c = map(int, input().split())\nD = [list(map(int, input().split()))for _ in range(c)]\n\n# \u96c6\u8a08\ndiago = [defaultdict(int)for _ in range(3)]\nfor i in range(n):\n    for j, color in enumerate(map(int, input().split())):\n        color -= 1\n        if (i+j) % 3 == 0:\n            diago[0][color] += 1\n        elif (i+j) % 3 == 1:\n            diago[1][color] += 1\n        else:\n            diago[2][color] += 1\n\n\n# 0\u5217\u76ee\u3092c\u306b\u3059\u308b\u3068\u304d\u306ec\u306b\u3059\u308b\u3068\u304d\u306e\u6700\u5c0f\u30b3\u30b9\u30c8\ncosts = [[0]*c for _ in range(3)]\nfor i in range(3):\n    for j in range(c):\n        for k, v in diago[i].items():\n            costs[i][j] += D[k][j]*v\n\nINF = 10**18\nans = INF\nfor trio in itertools.combinations(range(c), 3):\n    for color in itertools.permutations(trio, 3):\n        cost = sum(costs[i][j] for i, j in enumerate(color))\n        if cost < ans:\n            ans = cost\nprint(ans)"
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
