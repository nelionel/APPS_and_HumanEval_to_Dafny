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
        _SRC = "import sys\nsys.setrecursionlimit(4100000)\n\nmod = 10 ** 9 + 7\n\nN, K = map(int,input().split())\ngraph = [[] for _ in range(N)]\nfor _ in range(N-1):\n    a, b = map(int,input().split())\n    graph[a-1].append(b-1)\n    graph[b-1].append(a-1)\n\nans = K\n\ndef factorial(n, k, mod):\n    fact = 1\n    for integer in range(n, n-k, -1):\n        fact *= integer\n        fact %= mod\n    return fact\n\ndef dfs(parent, current):\n    ret = 1\n    for child in graph[current]:\n        if child != parent:\n            ret *= dfs(current, child)\n    L = len(graph[current])\n    R = K - 1\n    if parent != -1:\n        L -= 1\n        R -= 1\n    ret *= factorial(R, L, mod)\n    return ret % mod\n\nans *= dfs(-1, 0)\nans %= mod\n\nprint(ans)"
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
