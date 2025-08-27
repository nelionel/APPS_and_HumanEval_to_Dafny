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
        _SRC = "import sys\ninput = lambda: sys.stdin.readline().rstrip()\n\nN, M = list(map(int, input().split()))\nE = [[] for _ in range(N)]\nfor _ in range(M):\n    a, b = list(map(int, input().split()))\n    E[a-1].append(b-1)\n    E[b-1].append(a-1)\n\ninf = 1 << 20\nA, B, C = [], [], []\nX = [0] * N\nfor a in E[0]:\n    X[a] = 1\nA = [i for i in range(N) if X[i]==0]\nb = min([i for i in range(N) if X[i] == 1] + [inf])\nif b < inf:\n    for a in E[b]:\n        if X[a] == 1: X[a] = 2\n    B = [i for i in range(N) if X[i]==1]\nc = min([i for i in range(N) if X[i] == 2] + [inf])\nif c < inf:\n    for a in E[c]:\n        if X[a] == 2: X[a] = 3\n    C = [i for i in range(N) if X[i]==2]\n\nif max(X) == 2 and len(A) * len(B) * len(C) and (len(A) + len(B) + len(C) == N) and (len(A) * len(B) + len(B) * len(C) + len(A) * len(C) == M):\n    f = 0\n    for i in range(N):\n        for j in E[i]:\n            if X[i] == X[j]:\n                f = 1\n                break\n        if f: break\n    if f:\n        print(-1)\n    else:\n        print(*[x+1 for x in X])\nelse:\n    print(-1)\n"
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
