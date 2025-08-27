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
        _SRC = "# cook your dish here\nn , m = map(int,input().split(\" \"))\narr = []\nfor i in range(n):\n    arr.append([int(j) for j in input().split()])\nl = int(input())\ncheck = []\nfor i in range(l):\n    a, b = map(int,input().split())\n    check.append([a-1,b-1])\n\ne1 , e2 = 0 , 0\nfor i in range(l):\n    if e1 != -1:\n        if check[i][0] < n and check[i][1] < m:\n            e1 += arr[check[i][0]][check[i][1]]\n        else:\n            e1 = -1\n    if e2 != -1:\n        if check[i][0] < m and check[i][1] < n:\n            e2 += arr[check[i][1]][check[i][0]]\n        else:\n            e2 = -1\nprint(max(e1,e2))"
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
