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
        _SRC = "from collections import defaultdict\nimport sys\ninput = sys.stdin.readline\nN, M = list(map(int, input().split()))\n\n\nparent = [i for i in range(N)]\nrank = [0] * N\n\n\ndef find(i):\n    if parent[i] == i:\n        return i\n    else:\n        parent[i] = find(parent[i])\n        return parent[i]\n\n\ndef same(x, y):\n    return find(x) == find(y)\n\n\ndef unite(x, y):\n    x = find(x)\n    y = find(y)\n    if x == y:\n        return\n\n    if rank[x] > rank[y]:\n        parent[y] = x\n    else:\n        parent[x] = y\n        if rank[x] == rank[y]:\n            rank[y] += 1\n\n\nP = list(map(int, input().split()))\nfor i in range(M):\n    a, b = list(map(int, input().split()))\n    a, b = a - 1, b - 1\n    unite(a, b)\n\n\nd = defaultdict(list)\ncnt = defaultdict(int)\nfor i in range(N):\n    d[find(i)].append(P[i])\n\nfor i in range(N):\n    if find(i) == i:\n        d[i] = sorted(d[i], reverse=True)\n\nans = []\nfor i in range(N):\n    k = find(i)\n    ans.append(d[k][cnt[k]])\n    cnt[k] += 1\n\nprint(' '.join(map(str, ans)))\n"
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
