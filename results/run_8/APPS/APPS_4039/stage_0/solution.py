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
        _SRC = "def sign(x):\n    return (x > 0) - (x < 0)\n\n\ndef key(ab):\n    a, b = ab\n    return (2, -a - b) if b < 0 else (1, a)\n\n\ndef main():\n    n, r = list(map(int, input().split()))\n    for a, b in sorted((tuple(map(int, input().split())) for _ in range(n)), key=key):\n        if r < a:\n            r = -1\n            break\n        r += b\n    if r < 0:\n        print(\"NO\")\n    else:\n        print(\"YES\")\n\n\nmain()\n"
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
