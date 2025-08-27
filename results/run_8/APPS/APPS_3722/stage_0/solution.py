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
        _SRC = "from collections import defaultdict, deque, Counter\nfrom heapq import heappush, heappop, heapify\nimport math\nimport bisect\nimport random\nfrom itertools import permutations, accumulate, combinations, product\nimport sys\nimport string\nfrom bisect import bisect_left, bisect_right\nfrom math import factorial, ceil, floor\nfrom operator import mul\nfrom functools import reduce\n\n\nsys.setrecursionlimit(2147483647)\nINF = 10 ** 13\ndef LI(): return list(map(int, sys.stdin.readline().split()))\ndef I(): return int(sys.stdin.readline())\ndef LS(): return sys.stdin.readline().rstrip().split()\ndef S(): return sys.stdin.readline().rstrip()\ndef IR(n): return [I() for i in range(n)]\ndef LIR(n): return [LI() for i in range(n)]\ndef SR(n): return [S() for i in range(n)]\ndef LSR(n): return [LS() for i in range(n)]\ndef SRL(n): return [list(S()) for i in range(n)]\ndef MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]\nmod = 1000000007\n\n#a\u304bb\u306e\u3069\u3061\u3089\u304b\u306f\u7121\u9650\u306b\u5897\u3084\u305b\u308b\nn=I()\nc1=S()\nc2=S()\nc3=S()\nc4=S()\n\nif n<=3:\n    print((1))\n    return\n\nif c2==\"A\":\n    if c1==\"A\":\n        print((1))\n    else:\n        dp = [[0] * 2 for _ in range(n - 3)]\n        dp[0][0] = 1\n        dp[0][1] = 1\n        for i in range(1, n - 3):\n            dp[i][0] = sum(dp[i - 1]) % mod\n            dp[i][1] = dp[i - 1][0]\n        if c3==\"A\":\n            print((sum(dp[-1]) % mod))\n        else:\n            print((pow(2,n-3,mod)))\nelse:\n    if c4==\"B\":\n        print((1))\n    else:\n        dp = [[0] * 2 for _ in range(n - 3)]\n        dp[0][0] = 1\n        dp[0][1] = 1\n        for i in range(1, n - 3):\n            dp[i][0] = sum(dp[i - 1]) % mod\n            dp[i][1] = dp[i - 1][0]\n        if c3==\"B\":\n            print((sum(dp[-1]) % mod))\n        else:\n            print((pow(2,n -3,mod)))\n\n\n\n\n\n"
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
