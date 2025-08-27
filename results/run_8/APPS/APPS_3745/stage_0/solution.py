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
        _SRC = "# -*- coding:utf-8 -*-\n\n\"\"\"\n\ncreated by shuangquan.huang at 1/17/20\n\n\"\"\"\n\nimport collections\nimport time\nimport os\nimport sys\nimport bisect\nimport heapq\nfrom typing import List\n\n\ndef solve(N, M, edges):\n    if M == N*(N-1)//2:\n        return 'a' * N\n    \n    g = collections.defaultdict(list)\n    for u, v in edges:\n        g[u].append(v)\n        g[v].append(u)\n\n    s = ['', 'a', 'b', 'c']\n    for u in range(1, N+1):\n        mark = [3 for _ in range(N + 1)]\n        mark[0] = 0\n        mark[u] = 1\n        for v in g[u]:\n            mark[v] = 1\n    \n        for u in range(1, N+1):\n            if mark[u] == 3:\n                for v in g[u]:\n                    if mark[v] == 1:\n                        mark[v] = 2\n        \n        a, b, c = mark.count(1), mark.count(2), mark.count(3)\n        if a*(a-1)//2 + b*(b-1)//2 + c*(c-1)//2 + a*b + b*c != M:\n            continue\n        \n        if any([abs(mark[u] - mark[v]) > 1 for u, v in edges]):\n            continue\n            \n        return ''.join([s[mark[v]] for v in range(1, N+1)])\n    \n    return None\n    \n\nN, M = map(int, input().split())\nedges = []\nfor i in range(M):\n    u, v = map(int, input().split())\n    edges.append((u, v))\n    \ns = solve(N, M, edges)\nif s:\n    print('Yes')\n    print(s)\nelse:\n    print('No')"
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
