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
        _SRC = "n = int(input())\nx1, x2 = list(map(float, input().split()))\nx1 += 1e-10\nx2 -= 1e-10\nlines = [tuple(map(float, input().split())) for _ in range(n)]\nl1 = sorted((k * x1 + b, i) for i, (k, b) in enumerate(lines))\nl2 = sorted((k * x2 + b, i) for i, (k, b) in enumerate(lines))\nif [i for x, i in l1] == [i for x, i in l2]:\n    print('NO')\nelse:\n    print('YES')\n"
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
