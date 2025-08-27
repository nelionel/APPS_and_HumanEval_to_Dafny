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
        _SRC = "import sys\ninput = lambda: sys.stdin.readline().rstrip()\n\nANS = []\nT = int(input())\nfor _ in range(T):\n    N, Q = list(map(int, input().split()))\n    A = [int(a) for a in input().split()]\n    ans = sum(max(b - a, 0) for a, b in zip([0] + A, A))\n    ANS.append(ans)\n    for _ in range(Q):\n        l, r = list(map(int, input().split()))\n        l, r = l-1, r-1\n        if l == r:\n            ANS.append(ans)\n            continue\n        \n        ans -= max(A[l] - A[l-1], 0) if l else A[l]\n        if l < N - 1: ans -= max(A[l+1] - A[l], 0)\n        if r > l + 1: ans -= max(A[r] - A[r-1], 0)\n        if r < N - 1: ans -= max(A[r+1] - A[r], 0)\n        \n        A[l], A[r] = A[r], A[l]\n        \n        ans += max(A[l] - A[l-1], 0) if l else A[l]\n        if l < N - 1: ans += max(A[l+1] - A[l], 0)\n        if r > l + 1: ans += max(A[r] - A[r-1], 0)\n        if r < N - 1: ans += max(A[r+1] - A[r], 0)\n        \n        ANS.append(ans)\n\nprint(\"\\n\".join(map(str, ANS)))\n\n"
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
