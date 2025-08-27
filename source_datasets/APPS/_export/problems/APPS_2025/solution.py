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
        _SRC = "q = int(input())\nfor i in range(q):\n    n = int(input())\n    if n % 4 == 0:\n        print(n // 4)\n    elif n % 4 == 1 and n // 4 >= 2:\n        print(n // 4 - 1)\n    elif n % 4 == 2 and n // 4 >= 1:\n        print(n // 4)\n    elif n % 4 == 3 and n // 4 >= 3:\n        print(n // 4 - 1)\n    else:\n        print(-1)"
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
