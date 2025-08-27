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
        _SRC = "#!/usr/bin/env python3\n\n\nM = 10 ** 9 + 7\n\n\ndef solve(n, m, s, lst):\n\n    cnt = [0] * n\n    t = 0\n    for i in range(n):\n        if s[i] == '1':\n            t += 1\n        cnt[i] = t\n\n\n    dp = [[0] * (n + 1) for _ in range(n + 1)]\n    dp[0][0] = 1\n    r = 0\n    j = 0\n    for i in range(n):\n        while j < m:\n            lj, rj = lst[j]\n            if lj <= i:\n                r = max(r, rj)\n                j += 1\n            else:\n                break\n        if r <= i:\n            c = cnt[i]\n            if 0 < c:\n                dp[i + 1][cnt[i]] = (dp[i][c] + dp[i][c - 1]) % M\n            else:\n                dp[i + 1][0] = dp[i][0]\n        else:\n            for k in range(max(0, cnt[r] - r + i), min(i + 1, cnt[r]) + 1):\n                if 0 < k:\n                    dp[i + 1][k] = (dp[i][k] + dp[i][k - 1]) % M\n                else:\n                    dp[i + 1][0] = dp[i][0]\n\n    return dp[n][cnt[n - 1]]\n\n\ndef main():\n    n, m = input().split()\n    n = int(n)\n    m = int(m)\n    s = input()\n    lst = []\n    for _ in range(m):\n        l, r = input().split()\n        l = int(l) - 1\n        r = int(r) - 1\n        lst.append((l, r))\n\n    print((solve(n, m, s, lst)))\n\n\ndef __starting_point():\n    main()\n\n\n__starting_point()"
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
