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
        _SRC = "# import sys\n# sys.setrecursionlimit(10 ** 6)\n# import bisect\n# from collections import deque\n# from decorator import stop_watch\n# \n# \n# @stop_watch\ndef solve(N, K, S):\n    S = [int(s) for s in S]\n    point_l = 0\n    point_r = 0\n    # decision r\n    num_0 = 0 if S[0] == 1 else 1\n    flg = S[0]\n    for i in range(N):\n        if S[i] != flg:\n            if flg == 1:\n                num_0 += 1\n                if num_0 > K:\n                    point_r = i - 1\n                    break\n            flg = S[i]\n        if i == N - 1:\n            point_r = i\n            break\n    # measuring method\n    ans = point_r - point_l + 1\n    while point_r < N - 1:\n        # move point_l\n        for i in range(0, N):\n            if S[point_l + i] != S[point_l + i + 1]:\n                if S[point_l + i + 1] == 1:\n                    point_l += i + 1\n                    break\n        # move point_r\n        for i in range(1, N):\n            if point_r + i == N - 1:\n                point_r = N - 1\n                break\n            if S[point_r + i] != S[point_r + i + 1]:\n                if S[point_r + i + 1] == 0:\n                    point_r += i\n                    break\n        ans = max(ans, point_r - point_l + 1)\n\n    print(ans)\n\n\ndef __starting_point():\n    N, K = list(map(int, input().split()))\n    S = input()\n    solve(N, K, S)\n\n    # # test\n    # from random import randint\n    # from func import random_str\n    # solve()\n\n__starting_point()"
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
