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
        _SRC = "n = int(input())\n*A, = list(map(int, input().split()))\n\nseq = []\ncur = 1; cnt = 0\nfor a in A:\n    if cur == a:\n        cnt += 1\n    else:\n        seq.append(cnt)\n        cur = a; cnt = 1\nif cnt > 0:\n    seq.append(cnt)\nans = max(seq)\n\nl = len(seq)\ndp = [[0]*4 for i in range(l+1)]\nfor i in range(l):\n    one = i % 2 #12\n    s = seq[i]\n    for j in range(4):\n        dp[i+1][j] = max(dp[i+1][j], dp[i][j])\n        if not one: # 2\n            if j % 2 == 0:\n                dp[i+1][j] = max(dp[i+1][j], dp[i][j] + s)\n            else:\n                if j == 1:\n                    dp[i+1][j+1] = max(dp[i+1][j+1], dp[i][j] + s)\n        else: # 1\n            if j % 2 == 1:\n                dp[i+1][j] = max(dp[i+1][j], dp[i][j] + s)\n            else:\n                dp[i+1][j+1] = max(dp[i+1][j+1], dp[i][j] + s)\n#    print(dp[i+1])\nprint(max(dp[l]))\n\n\n\n"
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
