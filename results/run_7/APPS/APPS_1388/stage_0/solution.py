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
        _SRC = "import sys\ninput = lambda: sys.stdin.readline().rstrip()\nfrom collections import deque\nN = int(input())\nC, Y = [], []\nfor _ in range(N):\n    a, b, c = list(map(int, input().split()))\n    C.append(a)\n    Y.append(c - b)\n\nif sum(Y):\n    print(-1)\n    return\n\nX = [[] for i in range(N)]\nfor i in range(N-1):\n    x, y = list(map(int, input().split()))\n    X[x-1].append(y-1)\n    X[y-1].append(x-1)\n\nP = [-1] * N\nQ = deque([0])\nR = []\nwhile Q:\n    i = deque.popleft(Q)\n    R.append(i)\n    for a in X[i]:\n        if a != P[i]:\n            P[a] = i\n            X[a].remove(i)\n            deque.append(Q, a)\n\nfor i in R[1:]:\n    C[i] = min(C[i], C[P[i]])\n\nans = 0\nfor i in R[1:][::-1]:\n    if Y[i] * Y[P[i]] < 0:\n        ans += C[P[i]] * min(abs(Y[i]), abs(Y[P[i]]))\n    Y[P[i]] += Y[i]\n\nprint(ans * 2)\n"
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
