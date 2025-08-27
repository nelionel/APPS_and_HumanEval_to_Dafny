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
        _SRC = "T = int(input())\nfor _ in range(T):\n    n = int(input())\n    if n <= 3:\n        print(-1)\n    else:\n        left = []\n        for i in range(1, n + 1, 2):\n            left.append(i)\n        right = []\n        right.append(4)\n        right.append(2)\n        for i in range(6, n + 1, 2):\n            right.append(i)\n        right.reverse()\n\n        for i in left:\n            right.append(i)\n        \n        for i in right:\n            print(i, end = \" \")\n        print(\"\")"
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
