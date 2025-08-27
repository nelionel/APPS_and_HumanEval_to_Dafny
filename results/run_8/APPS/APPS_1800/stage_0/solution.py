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
        _SRC = "# You lost the game.\nn, m = map(int, input().split())\nA = list(map(int, input().split()))\nM = [list(map(int, input().split())) for _ in range(m)]\n\nj = m-1\nx = 2\nh = -1\nB = [-1 for _ in range(n+1)]\nwhile h < n and j >= 0:\n    h = M[j][1]\n    if h >= x:\n        B[h] = j\n        x = h+1\n    j -= 1\n\nO = [0 for _ in range(n)]\n\nfor i in range(n-1,x-2,-1):\n    O[i] = A[i]\n    del A[i]\n\nn2 = len(A)\n    \nR = A[:]\nR.sort()\n      \nd = 0\nf = n2-1\n\n\nc = 0\nfor i in range(n2-1,-1,-1):\n    j = B[i+1]\n    if j >= 0:\n        c = M[j][0]\n    if c == 1:\n        O[i] = R[f]\n        f -= 1\n    else:\n        O[i] = R[d]\n        d += 1\n\n    \nfor i in range(n):\n    print(O[i],end=\" \")\n        \n    \n    \n"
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
