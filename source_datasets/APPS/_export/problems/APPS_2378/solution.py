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
        _SRC = "from sys import stdin, setrecursionlimit\nfrom collections import deque\n\nsetrecursionlimit(10 ** 9)\nINF = 1 << 60\n\n\nMOD = 1000000007\nN = int(input())\nG = [[] for _ in range(N)]\nfor _ in range(N - 1):\n    a, b = list(map(int, input().split()))\n    G[a - 1].append(b - 1)\n    G[b - 1].append(a - 1)\n\npow2 = [1] * (N + 1)\nfor i in range(N):\n    pow2[i + 1] = pow2[i] * 2 % MOD\n\norder = []\nparent = [-1] * N\n\nstack = deque([0])\nwhile stack:\n    v = stack.pop()\n    order.append(v)\n    for nv in G[v]:\n        if parent[v] != nv:\n            parent[nv] = v\n            stack.append(nv)\n\nnumer = 0\nnums = [0] * N\n\nfor v in reversed(order):\n    tmp = 1\n    for nv in G[v]:\n        if parent[v] != nv:\n            nums[v] += nums[nv] + 1\n            tmp += pow2[nums[nv] + 1] - 1\n    tmp += pow2[N - nums[v] - 1] - 1\n    numer = (numer + pow2[N - 1] - tmp) % MOD\n\ndenom = pow2[N]\nans = numer * pow(denom, MOD - 2, MOD) % MOD\nprint(ans)\n"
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
