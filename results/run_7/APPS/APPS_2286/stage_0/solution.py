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
        _SRC = "from sys import stdout\n\nn = int(input())\n\n\nclass Person:\n\n    num = n - 1\n\n    def __init__(self, rel):\n        self.relationship = int(rel, 2)\n\n    def __getitem__(self, k):\n        return (self.relationship >> Person.num - k) & 1\n\n\nrel = [Person(input()) for _ in range(n)]\n\ndp = [[0] * n for _ in range(1 << n)]\n\nfor people in range(1, 1 << n):\n    ones = [i for i in range(n) if people & (1 << i)]\n    # print(f'ones: {ones}')\n    one_num = len(ones)\n\n    if one_num == 1:\n        dp[people][ones[0]] = [1]\n        continue\n\n    for i in ones:\n        dp[people][i] = [0] * (1 << one_num - 1)\n        pre_people = people ^ (1 << i)\n        for j in ones:\n            if j == i:\n                continue\n            for pre_s, times in enumerate(dp[pre_people][j]):\n                s = pre_s | (rel[j][i] << one_num - 2)\n                # print(f'dp[{people}][{i}][{s}]: {dp[people][i][s]}')\n                dp[people][i][s] += times\n\npeople = (1 << n) - 1\n\nfor s in range(1 << (n-1)):\n    ans = 0\n    for i in range(n):\n        ans += dp[people][i][s]\n    print(ans, end=' ')"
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
