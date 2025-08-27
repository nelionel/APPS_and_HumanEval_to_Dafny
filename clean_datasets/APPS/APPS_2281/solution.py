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
        _SRC = "n=int(input())\nA = [0] * (2*n)\nper1 = 0\nper2 = n\nfor i in range(1, n):\n    if i % 2==1:\n        A[per1] = i\n        A[per1+n-i] = i\n        per1+=1\n    else:\n        A[per2] = i\n        A[per2+n-i] = i\n        per2+=1\n\nA[-1] = n\nif n % 2 == 1:\n    A[n//2] = n\nelse:\n    A[-(n//2+1)] = n\nprint(' '.join(map(str, A)))"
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
