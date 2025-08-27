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
        _SRC = "D, N = list(map(int, input().split()))\n\nans = 0\nif D == 0:\n    if N % 100 != 0:\n        print(N)\n    else:\n        print((101))\nelif D == 1:\n    if N % 100 != 0:\n        for i in range(N):\n            ans += 100**D\n        print(ans)\n    else:\n        for i in range(N):\n            ans += 100**D\n        print((ans + 100))\nelse:\n    if N % 100 != 0:\n        for i in range(N):\n            ans += 100**D\n        print(ans)\n    else:\n        for i in range(N):\n            ans += 100**D\n        print((ans + 10000))\n"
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
