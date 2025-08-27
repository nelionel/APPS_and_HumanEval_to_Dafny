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
        _SRC = "# You lost the game.\nn = int(input())\nA = list(map(int, input().split()))\n\nV = [0 for _ in range(n)]\nG = V[:]\n\ndef visiter(i,d):\n    nonlocal V\n    nonlocal G\n    G[i] = d+1\n    V[i] = d+1\n    c = d+2\n    while 1:\n        if V[A[i]-1] and G[A[i]-1] > d:\n            return 1,c-G[A[i]-1],G[A[i]-1]-1-d,c\n        elif V[A[i]-1]:\n            return 0,0,c-1-d,c\n        else: \n            G[A[i]-1] = c\n            c += 1\n            V[A[i]-1] = 1\n            i = A[i]-1\n\n\n\nT = [1 for _ in range(n+1)]\nfor i in range(1,n+1):\n    T[i] = (T[i-1]*2) % (10**9 + 7)\n\nR = []\nd = 0\ni = 0\nc = 0\nfor i in range(n):\n    if V[i] == 0:\n        v,l,s,c = visiter(i,c)\n        if v:\n            R += [l]\n        d += s\n        \nr = T[d]\nfor x in R:\n    r = (r*(T[x]-2)) % (10**9 + 7)\nprint(r)\n"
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
