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
        _SRC = "def f(arr):\n    d = max(arr)\n    for i in range(len(arr)):\n        arr[i] = d - arr[i]\n\n\n# for _ in range(1):\nfor _ in range(int(input())):\n    n, k = list(map(int, input().split()))\n    # n = int(input())\n    arr = list(map(int, input().split()))\n    if k <= 2:\n        for i in range(k):\n            f(arr)\n    elif k % 2 == 1:\n        for i in range(3):\n            f(arr)\n    else:\n        for i in range(4):\n            f(arr)\n    print(*arr)\n"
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
