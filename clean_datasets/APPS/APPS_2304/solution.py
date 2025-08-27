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
        _SRC = "import sys\nimport math\nimport collections\nimport bisect\nimport itertools\n\n# import numpy as np\n\nsys.setrecursionlimit(10 ** 7)\nINF = 10 ** 16\nMOD = 10 ** 9 + 7\n# MOD = 998244353\n\nni = lambda: int(sys.stdin.readline().rstrip())\nns = lambda: list(map(int, sys.stdin.readline().rstrip().split()))\nna = lambda: list(map(int, sys.stdin.readline().rstrip().split()))\nna1 = lambda: list([int(x) - 1 for x in sys.stdin.readline().rstrip().split()])\n\n\n# ===CODE===\n\ndef main():\n    n, m = ns()\n    e = [[] for _ in range(n)]\n    for _ in range(m):\n        l, r, d = ns()\n        l, r = l - 1, r - 1\n        e[l].append([r, d])\n        e[r].append([l, -d])\n\n    visited = [False] * n\n    dist_mat = [INF] * n\n\n    for i in range(n):\n        if visited[i]:\n            continue\n        que = collections.deque()\n        que.append([i, 0])\n        visited[i] = True\n        dist_mat[i] = 0\n        while que:\n            idx, dist = que.popleft()\n            for ei, di in e[idx]:\n                if visited[ei]:\n                    if dist + di == dist_mat[ei]:\n                        continue\n                    else:\n                        print(\"No\")\n                        return\n                else:\n                    visited[ei] = True\n                    dist_mat[ei] = dist + di\n                    que.append([ei, dist + di])\n\n    print(\"Yes\")\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
