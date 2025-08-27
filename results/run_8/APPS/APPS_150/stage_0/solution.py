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
        _SRC = "def is_izi(k):\n    i = 2\n    while (i * i <= k):\n        if (k % i == 0):\n            return 0\n        i += 1\n    return 1\nn = int(input())\nif (is_izi(n)):\n    print(1)\nelif n % 2 == 0:\n    print(2)\nelif n % 2 == 1:\n    if (is_izi(n - 2)):\n        print(2)\n    else:\n        print(3)"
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
