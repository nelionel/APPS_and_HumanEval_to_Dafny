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
        _SRC = "n = int(input())\nL = list(map(int, input().split()))\nm = int(input())\nA = list(map(int, input().split()))\nS = list(map(int, input().split()))\n\nD = {}\nfor i in range(n):\n    if L[i] in list(D.keys()):\n        D[L[i]] += 1\n    else:\n        D[L[i]] = 1\nM = [[0,0,i+1] for i in range(m)]\nfor i in range(m):\n    if A[i] in list(D.keys()):\n        M[i][0] += D[A[i]]\n    if S[i] in list(D.keys()):\n        M[i][1] += D[S[i]]\n\ndef ct(a):\n    return a[0],a[1]\n\nM.sort(key=ct,reverse=True)\nprint(M[0][2])\n"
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
