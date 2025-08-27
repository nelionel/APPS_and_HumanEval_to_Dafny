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
        _SRC = "n = int(input())\nA = list(map(int, input().split()))\nif n == 1:\n    if A[0] >= 0:\n        print(A[0])\n    else:\n        print(-A[0]-1)\n    return\nfor i in range(n):\n    if A[i] < 0:\n        pass\n    else:\n        A[i] = -A[i]-1\nif n % 2 == 0:\n    print(*A)\n    return\nmim = 0\nindmim = 0\nfor i in range(n):\n    if A[i] < mim:\n        mim = A[i]\n        indmim = i\nA[indmim] = -A[indmim]-1\nprint(*A)\n"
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
