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
        _SRC = "from collections import deque\n\nN, M = map(int, input().split())\nL = [list(map(int, input().split())) for _ in range(M)]\nlink = [[] for _ in range(N)]\n\nfor i in range(M):\n    link[L[i][0]-1].append(L[i][1]-1)\n    link[L[i][1]-1].append(L[i][0]-1)\n\nchecked = [-1 for _ in range(N)]\nchecked[0] = 0\nd = deque([0])\nwhile d:\n    now = d.popleft()\n    for i in range(len(link[now])):\n        if checked[link[now][i]] == -1:\n            checked[link[now][i]] = now + 1\n            d.append(link[now][i])\n\n\nflag = False\nfor i in range(1, N):\n    if checked[i] == -1:\n        flag = True\n        break\n\nif flag:\n    print('No')\nelse:\n    print('Yes')\n    for i in range(1, N):\n        print(checked[i])"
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
