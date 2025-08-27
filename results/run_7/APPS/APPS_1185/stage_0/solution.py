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
        _SRC = "from itertools import accumulate\n\n\ndef main():\n    n, m, k = list(map(int, input().split()))\n    \n    a = list(map(int, input().split()))\n    km = k * m\n    \n    if m == 1:\n        a.sort(reverse=True)\n        print(sum(a[:k]))\n        return\n\n    a = list(accumulate(a))\n    a.append(0)\n\n    if n == km:\n        print(a[n-1])\n        return\n\n    d = [[0] * (n+1) for _ in range(k+1)]\n\n    for i in range(m - 1, n):\n        _k = (i + 1) // m if i < km else k\n        for j in range(1, _k + 1):\n            if i == j*m-1:\n                d[j][i] = a[i]\n            else:\n                d[j][i] = max(d[j][i-1], a[i] - a[i-m] + d[j-1][i-m])\n\n    print(d[k][n-1])\n\n\ndef __starting_point():\n    main()\n\n\n__starting_point()"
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
