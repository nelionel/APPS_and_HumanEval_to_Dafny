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
        _SRC = "import sys\n\nT = int(sys.stdin.readline().strip())\nfor t in range(0, T):\n    n, k = list(map(int, sys.stdin.readline().strip().split()))\n    if k % 3 != 0:\n        if n % 3 == 0:\n            print(\"Bob\")\n        else:\n            print(\"Alice\")\n    else:\n        n = n % (k + 1)\n        if n == k:\n            print(\"Alice\")\n        elif n % 3 == 0:\n            print(\"Bob\")\n        else:\n            print(\"Alice\")"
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
