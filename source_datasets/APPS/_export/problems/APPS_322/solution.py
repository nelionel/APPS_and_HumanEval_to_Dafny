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
        _SRC = "n = int(input())\nlcnt = 0\nrcnt = 0\nfor i in range(n):\n    x, y = map(int, input().split())\n    if x < 0:\n        lcnt += 1\n    else:\n        rcnt += 1\n\nif (lcnt <= 1 or rcnt <= 1):\n    print(\"Yes\")\nelse:\n    print(\"No\")"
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
