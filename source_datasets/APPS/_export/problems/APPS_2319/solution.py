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
        _SRC = "def num(c):\n    return ord(c) - 97\n\nimport sys\ninput = sys.stdin.readline\n\nt = int(input())\nfor _ in range(t):\n    n = int(input())\n    s1 = input().strip()\n    s2 = input().strip()\n\n    char1 = [0] * 26\n    char2 = [0] * 26\n    for c in s1:\n        char1[num(c)] += 1\n    for c in s2:\n        char2[num(c)] += 1\n    if char1 != char2:\n        print(-1)\n        continue\n\n    dp = [[(False, 0, 0) for j in range(n+1)] for i in range(n + 1)]\n    dp[0][0] = [True, 0,[0]*26]\n\n    def upd(a, b, val, sett):\n        if not dp[a][b][0] or val > dp[a][b][1]:\n            dp[a][b] = (True, val, sett)\n    \n    for i in range(n):\n        for j in range(n):\n            valid, val, tab = dp[i][j]\n            if not valid:\n                continue\n            \n            top = s1[i]\n            bot = s2[j]\n\n            if top == bot:\n                #upd(i+1, j+1, val + 1, tab)\n                if not dp[i + 1][j + 1][0] or val + 1 > dp[i + 1][j + 1][1]:\n                    dp[i + 1][j + 1] = [True, val + 1, tab]\n\n            if tab[num(top)] > 0:\n                sett = tab[:]\n                sett[num(top)] -= 1\n                \n                #upd(i+1, j, val, sett)\n                if not dp[i + 1][j][0] or val > dp[i + 1][j][1]:\n                    dp[i + 1][j] = [True, val, sett]\n\n            sett = tab[:]\n            sett[num(bot)] += 1\n            #upd(i, j + 1, val, sett)\n            if not dp[i][j + 1][0] or val > dp[i][j + 1][1]:\n                dp[i][j + 1] = [True, val, sett]\n\n            del dp[i][j][2]\n\n    poss = [dp[i][n][1] for i in range(n + 1)]\n        \n\n    print(n - max(poss))\n            \n    \n"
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
