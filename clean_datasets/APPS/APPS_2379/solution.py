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
        _SRC = "N,K,C = map(int,input().split())\nS = input()\nL = []\nR = []\ni = 0\nwhile i < N:\n    if S[i] == \"o\":\n        L.append(i)\n        i += C\n    i += 1\nj = N-1\nwhile j >= 0:\n    if S[j] == \"o\":\n        R.append(j)\n        j -= C\n    j -= 1   \nfor i in range(K):\n    if L[i] == R[K-1-i]:\n        print(L[i]+1)"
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
