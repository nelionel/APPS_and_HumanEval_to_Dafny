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
        _SRC = "from sys import stdin\n\n\ndef solve():\n    n = int(stdin.readline())\n    m = list(map(int, stdin.readline().split()))\n    msl = [-1] * n\n    msp = [n] * n\n    q = []\n    for i in range(n):\n        while q and m[q[-1]] > m[i]:\n            q.pop()\n        if q:\n            msl[i] = q[-1]\n        q.append(i)\n    q = []\n    for i in range(n - 1, -1, -1):\n        while q and m[q[-1]] > m[i]:\n            q.pop()\n        if q:\n            msp[i] = q[-1]\n        q.append(i)\n\n    dp1 = [0] * n\n    for i in range(n):\n        dp1[i] = m[i] * (i - msl[i])\n        if msl[i] != -1:\n            dp1[i] += dp1[msl[i]]\n    dp2 = [0] * n\n    for i in range(n - 1, -1, -1):\n        dp2[i] += m[i] * (msp[i] - i)\n        if msp[i] != n:\n            dp2[i] += dp2[msp[i]]\n    ansm = 0\n    answc = 0\n    for i in range(n):\n        cur = dp1[i] + dp2[i] - m[i]\n        if cur > answc:\n            answc = cur\n            ansm = i\n    i = ansm\n    cur = [0] * n\n    cur[i] = m[i]\n    for j in range(i + 1, n):\n        cur[j] = min(cur[j - 1], m[j])\n    for j in range(i - 1, -1, -1):\n        cur[j] = min(cur[j + 1], m[j])\n    print(*cur)\n\n\nfor i in range(1):\n    solve()\n"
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
