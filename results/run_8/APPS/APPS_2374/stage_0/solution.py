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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n    from bisect import bisect_left, bisect_right\n    sys.setrecursionlimit(10**9)\n\n    N, M = map(int, input().split())\n    AB = []\n    for i in [0]*N:\n        A, B = map(int, input().split())\n        AB.append((A, B))\n    AB.sort(key=lambda x:x[0])\n\n    POWER = 1\n    x = [0] * (N+1)\n    x[0] = AB[0][POWER]\n    for i in range(N-1):\n        x[i+1] = AB[i][POWER] ^ AB[i+1][POWER]\n    x[N] = AB[N-1][POWER]\n\n    graph = [ [] for _ in [0]*(N+1) ]\n    for i in range(1, M+1):\n        L, R = map(int, input().split())\n        L = bisect_left(AB, (L, 0))\n        R = bisect_right(AB, (R, 1))\n        graph[L].append((R, i))\n        graph[R].append((L, i))\n\n    ans = []\n    POS = 0\n    ID = 1\n    def dfs(v):\n        used[v] = True\n        res = x[v]\n        for edge in graph[v]:\n            if used[edge[POS]]: continue\n            r = dfs(edge[POS])\n            if r: ans.append(edge[ID])\n            res ^= r\n        return res\n\n    used = [False] * (N+1)\n    for i in range(N+1):\n        if used[i]: continue\n        if dfs(i):\n            print(-1)\n            return\n\n    print(len(ans))\n    ans.sort()\n    print(*ans)\n\n\nmain()"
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
