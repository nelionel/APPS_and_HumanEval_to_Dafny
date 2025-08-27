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
        _SRC = "N, M, X = list(map(int, input().split()))\nA = [0]*N\n\nfor i in range(N):\n    A[i] = list(map(int, input().split()))\n\nmin_sump = -1\nfor i in range(2**(N+1)):\n    sump = 0\n    sume = [0]*M\n    for j in range(N):\n        ns = \"0\" + str(N) +\"b\"\n        bi = format(i,ns)\n        if bi[-1-j] == \"1\":\n            sump += A[j][0]\n            sume = list(map(sum, zip(sume, A[j][1:])))\n    if all([i >= X for i in sume]):\n        if min_sump == -1:\n            min_sump = sump\n        else:\n            min_sump = min(min_sump,sump)\n\nprint(min_sump)"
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
