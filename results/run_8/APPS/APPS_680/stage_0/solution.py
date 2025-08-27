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
        _SRC = "ax, ay = list(map(int, input().split()))\nbx, by = list(map(int, input().split()))\ncx, cy = list(map(int, input().split()))\n\n\ndef f(cx, ax, bx, cy, ay, by):\n    mxy = max(ay, by, cy)\n    mny = min(ay, by, cy)\n    print(abs(cx - bx) + mxy - mny + 1)\n    for i in range(mny, mxy + 1):\n        print(ax, i)\n    if cx <= bx:\n        for i in range(cx, ax):\n            print(i, cy)\n        for i in range(ax + 1, bx + 1):\n            print(i, by)\n    else:\n        for i in range(bx, ax):\n            print(i, by)\n        for i in range(ax + 1, cx + 1):\n            print(i, cy)\n\n\nif cx <= ax <= bx or bx <= ax <= cx:\n    f(cx, ax, bx, cy, ay, by)\nelif cx <= bx <= ax or ax <= bx <= cx:\n    f(cx, bx, ax, cy, by, ay)\nelif bx <= cx <= ax or ax <= cx <= bx:\n    f(bx, cx, ax, by, cy, ay)\n"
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
