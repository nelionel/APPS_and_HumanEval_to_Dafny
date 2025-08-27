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
        _SRC = "from collections import defaultdict\nimport sys\ninput = sys.stdin.readline\n'''\nfor CASES in range(int(input())):\nn, m = map(int, input().split())\nn = int(input())\nA = list(map(int, input().split()))\nS = input().strip()\nsys.stdout.write(\" \".join(map(str,ans))+\"\\n\")\n'''\ninf = 100000000000000000  # 1e17\nmod = 998244353\n\nn, m = list(map(int, input().split()))\nA = [0] + sorted(list(map(int, input().split())))\n\nans = 0\n\nf = [[0] * (n + 10) for _ in range(m + 10)]\n\nfor x in range(1,(A[n] - A[1]) // (m - 1) + 1):\n    for i in range(1, n + 1):\n        f[1][i] = 1\n    for i in range(2, m + 1):\n        sum = 0\n        pre = 1\n        for j in range(1, n + 1):\n            while pre <= n and A[pre] + x <= A[j]:\n                sum += f[i - 1][pre]\n                sum %= mod\n                pre += 1\n            f[i][j] = sum\n    for i in range(1, n + 1):\n        ans += f[m][i]\n        ans %= mod\nprint(ans)\n\n\n# the end\n"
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
