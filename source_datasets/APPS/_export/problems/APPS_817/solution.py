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
        _SRC = "import sys\ns = input().strip()\nN = len(s)\nif len(s) == 1:\n    print(1, s[0])\n    return\nX = [s[-1], s[-2]+s[-1] if s[-2]!=s[-1] else \"\"]\nY = [1, 2 if s[-2]!=s[-1] else 0]\nfor i in range(N-3, -1, -1):\n    c = s[i]\n    k1 = c+X[-1]\n    ng = Y[-1]+1\n    if ng > 10:\n        k1 = k1[:5] + \"...\" + k1[-2:]\n    if c == s[i+1] and k1 > X[-2]:\n        k1 = X[-2]\n        ng = Y[-2]\n    X.append(k1)\n    Y.append(ng)\nfor i in range(N-1, -1, -1):\n    print(Y[i], X[i])\n"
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
