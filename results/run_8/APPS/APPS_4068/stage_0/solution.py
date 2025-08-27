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
        _SRC = "import sys\n\nN, M = list(map(int, input().split()))\n\na = [False]*(N+1)\nfor i in range(M):\n    a[int(input())] = True\n\nb = [0]*(N+1)\n\nif N < 2:\n    print((1))\n    return\n\nb[-1] = 1\n\nfor i in reversed(list(range(0, N))):\n    if a[i]:\n        b[i] = 0\n        continue\n    if i == N-1:\n        b[i] = b[i+1]\n    else:\n        b[i] = (b[i+1] + b[i+2])%(10**9+7)\n\nprint((b[0]))\n\n\n\n"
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
