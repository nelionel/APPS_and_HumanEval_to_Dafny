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
        _SRC = "x1, y1, x2, y2 = map(int, input().split())\n#diagonal\nif x1 != x2 and y1 != y2:\n    if abs(x1 - x2) == abs(y1 - y2):\n        print(x1, y2, x2, y1)\n    else:\n        print(-1)\n#same side\nelif x1 == x2:\n    aux = abs(y2 - y1)\n    print(x1 + aux, y1, x1 + aux, y2)\nelif y1 == y2:\n    aux = abs(x2 - x1)\n    print(x1, y1 + aux, x2, y1 + aux)"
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
