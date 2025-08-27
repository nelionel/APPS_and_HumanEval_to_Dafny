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
        _SRC = "from copy import deepcopy\nimport itertools\nfrom bisect import bisect_left\nfrom bisect import bisect_right\nimport math\nfrom collections import deque\nfrom collections import Counter\n\n\ndef read():\n    return int(input())\n\n\ndef readmap():\n    return map(int, input().split())\n\n\ndef readlist():\n    return list(map(int, input().split()))\n\n\nn, m, d = readmap()\nA = readlist()\nAind = dict([(A[i], i) for i in range(n)])\nA.sort()\n\nq = deque()\na = A[0]\nans = [0] * n\nans[Aind[a]] = 1\nmaxday = 1\n\nq.append((a, 1))\nfor i in range(1, n):\n    if A[i] > q[0][0] + d:\n        ans[Aind[A[i]]] = q[0][1]\n        q.append((A[i], q[0][1]))\n        q.popleft()\n    else:\n        maxday += 1\n        ans[Aind[A[i]]] = maxday\n        q.append((A[i], maxday))\n\nprint(maxday)\nprint(\" \".join(list(map(str, ans))))"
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
