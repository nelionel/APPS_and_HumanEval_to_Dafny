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
        _SRC = "n = int(input())\nif n >= 5:\n    print(n)\n    for i in range(1, n + 1, 2):\n        print(i, end = ' ')\n    for i in range(2, n + 1, 2):\n        print(i, end = ' ')\nelif n == 4:\n    print(4)\n    print(3, 1, 4, 2)\nelif n == 3:\n    print(2)\n    print(1, 3)\nelse:\n    print(1)\n    print(1)"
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
