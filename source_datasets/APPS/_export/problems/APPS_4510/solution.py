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
        _SRC = "from collections import deque\nn, k = map(int, input().split())\nA = list(map(int, input().split()))\nB = deque()\nB.append(A[0])\nnc = {}\nfor i in set(A):\n    nc[i] = 0\nnc[A[0]] = 1\nfor i in range(1, n):\n    if nc[A[i]] == 0:\n        if len(B) == k:\n            nc[B[0]] -= 1\n            B.popleft()\n        B.append(A[i])\n        nc[A[i]] += 1\n    else:\n        pass\nprint(len(B))\nprint(*list(B)[::-1])"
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
