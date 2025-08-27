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
        _SRC = "from collections import deque\n\n\ndef bfs(start):\n    res = []\n    queue = deque([start])\n    while queue:\n        vertex = queue.pop()\n        if not vis[vertex]:\n            vis[vertex] = 1\n            res.append(vertex)\n            for i in s[vertex]:\n                if not vis[i]:\n                    queue.append(i)\n    return res\n\nn, m = [int(i) for i in input().split()]\ns = [[] for i in range(n)]\nfor i in range(m):\n    a, b = [int(i) for i in input().split()]\n    s[a-1].append(b-1)\n    s[b-1].append(a-1)\nvis = [0 for i in range(n)]\nr = 0\nfor i in range(n):\n    if not vis[i]:\n        d = bfs(i)\n        for j in d:\n            if len(s[j]) != len(d)-1:\n                r = 1\n                print(\"NO\")\n                break\n    if r:\n        break\nelse:\n    print(\"YES\")"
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
