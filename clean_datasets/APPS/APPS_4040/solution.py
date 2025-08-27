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
        _SRC = "\nfrom collections import defaultdict,deque\nimport sys,heapq,bisect,math,itertools,string,queue,copy,time\nsys.setrecursionlimit(10**8)\nINF = float('inf')\nmod = 10**9+7\neps = 10**-7\ndef inp(): return int(sys.stdin.readline())\ndef inpl(): return list(map(int, sys.stdin.readline().split()))\ndef inpl_str(): return list(sys.stdin.readline().split())\n\nN,M,d = inpl()\nCC = inpl()\n\nif sum(CC) + (d-1)*(M+1) < N:\n    print(\"NO\")\nelse:\n    x = 0\n    ans = [0]*(d-1)\n    i = 0\n    for i in range(M):\n        ans += [i+1] * CC[i]\n        ans += [0] * (d-1)\n\n    L = len(ans) - N\n    ans2 = []\n    for a in ans:\n        if a == 0 and L > 0:\n            L -= 1\n        else:\n            ans2.append(a)\n\n    print(\"YES\")\n    print(\" \".join(map(str,ans2)))\n"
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
