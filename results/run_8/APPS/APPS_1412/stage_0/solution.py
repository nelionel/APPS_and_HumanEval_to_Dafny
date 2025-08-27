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
        _SRC = "from heapq import heappop, heappush\n\nn, k = [int(x) for x in input().split()]\ncs = []\nfor i in range(n):\n    l, r = [int(x) for x in input().split()]\n    cs.append((l, r, i+1))\ncs.sort()\nh = []\nlcs = set()\nfor i in range(k-1):\n    heappush(h, [cs[i][1], cs[i][2]])\n    lcs.add(cs[i][2])\nl = -1\npoped = []\npush_i = k-1\nfor i in range(k-1, n):\n    heappush(h, [cs[i][1], cs[i][2]])\n    d = h[0][0] - cs[i][0]\n    if d > l:\n        l = d\n        for j in range(push_i, i+1):\n            lcs.add(cs[j][2])\n        for e in poped:\n            lcs.remove(e)\n        push_i = i+1\n        poped = []\n    poped.append(heappop(h)[1])\n\nprint(l+1)\nif l == -1:\n    for i in range(1, k+1):\n        print(i, end=' ')\n\nelse:\n    for i in lcs:\n        print(i, end=' ')\n\n"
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
