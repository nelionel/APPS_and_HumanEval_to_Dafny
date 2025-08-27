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
        _SRC = "from collections import defaultdict,deque\nimport sys,heapq,bisect,math,itertools,string,queue,copy,time\nsys.setrecursionlimit(10**8)\nINF = float('inf')\nmod = 10**9+7\neps = 10**-7\ndef inp(): return int(sys.stdin.readline())\ndef inpl(): return list(map(int, sys.stdin.readline().split()))\ndef inpl_str(): return list(sys.stdin.readline().split())\n\nH,W = inpl()\nrr = inpl()\ncc = inpl()\n\nMAP = [[-1]*W for _ in range(H)]\n\nfor x,c in enumerate(cc):\n    for y in range(c):\n        MAP[y][x] = 1\n    if c < H:\n        MAP[c][x] = 0\n\n\nfor y,r in enumerate(rr):\n    for x in range(r):\n        if MAP[y][x] == 0:\n            print(0)\n            return\n        MAP[y][x] = 1\n    if r < W:\n        if MAP[y][r] == 1:\n            print(0)\n            return\n        MAP[y][r] = 0\n\ncnt = 0\nfor y in range(H):\n    for x in range(W):\n        if MAP[y][x] == -1:\n            cnt += 1\n\nprint(pow(2,cnt,mod))\n"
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
