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
        _SRC = "import sys\n\nreadline = sys.stdin.readline\nMOD = 10 ** 9 + 7\nINF = float('INF')\nsys.setrecursionlimit(10 ** 5)\n\n\ndef main():\n    N = int(readline())\n    L = 2 * N\n    floor = [[0, 0] for _ in range(L)]\n    com = dict()\n\n    for i in range(1, N + 1):\n        A, B = map(int, readline().split())\n        com[i] = [-1, -1]\n        if A != -1:\n            if floor[A - 1][1] == 0:\n                floor[A - 1] = [i, 1]\n                com[i][0] = A - 1\n            else:\n                return print(\"No\")\n        if B != -1:\n            if floor[B - 1][1] == 0:\n                floor[B - 1] = [i, 2]\n                com[i][1] = B - 1\n            else:\n                return print(\"No\")\n        if A != -1 and B != -1:\n            if A >= B:\n                return print(\"No\")\n\n    dp = [False] * (L + 1)\n\n    if floor[0][1] == 2:\n        return print(\"No\")\n    else:\n        dp[0] = True\n\n    for i in range(L):\n        if not dp[i]:\n            continue\n        for j in range(i + 1, L, 2):\n            ok = True\n            w = (j - i + 1) // 2\n            for k in range(w):\n                p = i + k\n                q = i + w + k\n                if floor[p][1] == 2 or floor[q][1] == 1:\n                    ok = False\n                if floor[p][1] == 1 and floor[q][1] == 2:\n                    if floor[p][0] != floor[q][0]:\n                        ok = False\n                if floor[p][1] == 1:\n                    f = floor[p][0]\n                    if com[f][1] != q and com[f][1] != -1:\n                        ok = False\n                if floor[q][1] == 2:\n                    f = floor[q][0]\n                    if com[f][0] != p and com[f][0] != -1:\n                        ok = False\n            if ok:\n                dp[j + 1] = True\n\n    print(\"Yes\") if dp[L] else print(\"No\")\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
