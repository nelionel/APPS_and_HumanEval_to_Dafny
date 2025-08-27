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
        _SRC = "from sys import stdin\nfrom heapq import heappop, heappush, heapify\ndef main():\n    n = int(stdin.readline())\n    a = stdin.readline().split()\n    q = []\n    p = 0\n    c = 0\n    l = [0] * (n + 1)\n    r = [0] * (n + 1)\n    k = [0] * (n + 1)\n    pa = [0] * (n + 1)\n    for i, x in enumerate(a):\n        if x == a[p]:\n            c += 1\n        else:\n            l[p] = p - 1\n            k[p] = k[i-1] = c\n            pa[p] = i - 1\n            pa[i-1] = p\n            r[i-1] = i\n            q.append((-c, p))\n            p = i\n            c = 1\n    q.append((-c, p))\n    l[p] = p - 1\n    k[p] = k[n-1] = c\n    pa[p] = n - 1\n    pa[n-1] = p\n    r[n-1] = n\n    heapify(q)\n    ans = 0\n    while len(q):\n        c, p = heappop(q)\n        c = -c\n        if k[p] > c:\n            continue\n        ans += 1\n        ls = l[p]\n        rs = r[pa[p]]\n        if ls >= 0 and rs < n and a[ls] == a[rs]:\n            nc = k[ls] + k[rs]\n            nl, nr = pa[ls], pa[rs]\n            k[nl] = k[nr] = k[ls] = k[rs] = nc\n            pa[nr] = nl\n            pa[nl] = nr\n            heappush(q, (-nc, nl))\n        else:\n            if ls >= 0:\n                r[ls] = rs\n            if rs < n:\n                l[rs] = ls\n    print (ans)\nmain()"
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
