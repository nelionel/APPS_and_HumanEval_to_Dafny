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
        _SRC = "import sys\n\ns = sys.stdin.readline().strip()\nif s[0] != '0':\n    s = '0'+ s\n\nans = [[[10**9 for i in range (0, 10)] for j in range (0, 10)] for k in range (0, 10)]\n\nfor n in range (0, 20):\n    for i in range (0, 10):\n        for j in range (0, 10):\n            for k in range (0, 10):\n                if (k == i or k == j):\n                    ans[i][j][k] = 1\n                else:\n                    ans[i][j][k] = min([ans[i][j][k], 1+ans[i][j][(k-i+10)%10], 1+ans[i][j][(k-j+10)%10]])\n\nx = [0] * 10\nfor i in range (0, len(s)-1):\n    x[(int(s[i+1])-int(s[i])+10)%10] = x[(int(s[i+1])-int(s[i])+10)%10] + 1\n\n\nfor i in range (0, 10):\n    ans2 = [0] * 10\n    for j in range (0, 10):\n        for k in range (0, 10):\n            ans2[j] = ans2[j] + (ans[i][j][k]-1) * x[k]\n        if ans2[j] >= 10 ** 8:\n            ans2[j] = -1\n    print(\" \".join(list(map(str,ans2))))\n"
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
