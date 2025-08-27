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
        _SRC = "N, x = [int(n) for n in input().split(\" \")]\nA = [int(a) for a in input().split(\" \")]\n\ncnt = 0\nif A[0] > x:\n  cnt += A[0] - x\n  A[0] = x\n\nfor i in range(1, len(A)):\n  if A[i] + A[i - 1] > x:\n    cnt += A[i] + A[i - 1] - x\n    A[i] = x - A[i - 1]\n\nprint(cnt)"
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
