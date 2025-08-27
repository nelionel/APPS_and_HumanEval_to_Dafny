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
        _SRC = "N = int(input())\nS =  input()\nans = S.count(\"R\") * S.count(\"G\") * S.count(\"B\")\nfor i in range(N-2):\n    r = S[i]\n    for j in range(i+1,N-1):\n        g = S[j]\n        if r == g:\n            continue\n        k = 2*j - i\n        if k >= N:\n            continue\n        b = S[k]\n        if r != b and g != b:\n            ans -= 1\nprint(ans)"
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
