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
        _SRC = "def NOD(x, y):\n    while (y != 0):\n        x = x % y\n        x, y = y, x\n    return x\ndef main():\n    l, r = map(int, input().split())\n    for a in range(l, r - 1):\n        for b in range(a, r):\n            for c in range(b, r + 1):\n                if NOD(a, b) == 1 and NOD(b, c) == 1 and NOD(a, c) != 1:\n                    print(a, b, c)\n                    return\n    print(-1)\nmain()"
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
