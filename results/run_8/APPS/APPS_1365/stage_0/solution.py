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
        _SRC = "def main():\n    n, k = list(map(int, input().split()))\n    cnt = [[[0] * 21 for _ in (0, 1)] for _ in range(n + 1)]\n    edges, mod = [[] for _ in range(n + 1)], 1000000007\n    for _ in range(n - 1):\n        u, v = list(map(int, input().split()))\n        edges[u].append(v)\n        edges[v].append(u)\n\n    def dfs(u, f):\n        cnt[u][0][0] = cnt[u][1][k] = 1\n        for v in edges[u]:\n            if v != f:\n                dfs(v, u)\n                tmp0, tmp1 = [0] * 21, [0] * 21\n                for i in range(k + 1):\n                    for j in range(k + 1):\n                        if i != k:\n                            tmp0[j if i < j else i + 1] += cnt[u][0][j] * cnt[v][0][i]\n                        if i < j:\n                            tmp1[j] += cnt[u][1][j] * cnt[v][0][i]\n                        elif i != k:\n                            tmp0[i + 1] += cnt[u][1][j] * cnt[v][0][i]\n                        if i > j:\n                            tmp1[i - 1] += cnt[u][0][j] * cnt[v][1][i]\n                        else:\n                            tmp0[j] += cnt[u][0][j] * cnt[v][1][i]\n                        tmp1[max(i - 1, j)] += cnt[u][1][j] * cnt[v][1][i]\n                for i in range(21):\n                    tmp0[i] %= mod\n                    tmp1[i] %= mod\n                cnt[u][0] = tmp0\n                cnt[u][1] = tmp1\n\n    dfs(1, 1)\n    print(sum(cnt[1][1][j] for j in range(k + 1)) % mod)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
