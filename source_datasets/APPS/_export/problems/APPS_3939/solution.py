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
        _SRC = "import sys\ninput = lambda: sys.stdin.readline().rstrip()\nT = int(input())\nfor _ in range(T):\n    N, K = list(map(int, input().split()))\n    A = [int(a) for a in input().split()]\n    if K not in A:\n        print(\"no\")\n        continue\n    \n    if N == 1 or (A[0] >= K and A[1] >= K):\n        print(\"yes\")\n        continue\n    \n    for i in range(2, N):\n        if A[i] >= K and (A[i-1] >= K or A[i-2] >= K):\n            print(\"yes\")\n            break\n    else:\n        print(\"no\")\n        continue\n"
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
