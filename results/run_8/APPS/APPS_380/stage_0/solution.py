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
        _SRC = "ax, ay = list(map(int, input().split()))\nbx, by = list(map(int, input().split()))\ncx, cy = list(map(int, input().split()))\nif (ax == bx == cx)or(ay == by == cy):\n    ans = 1\nelif (ax == bx)and((cy <= min(ay, by))or(cy >= max(ay, by))):\n    ans = 2\nelif (ax == cx)and((by <= min(ay, cy))or(by >= max(ay, cy))):\n    ans = 2\nelif (cx == bx)and((ay <= min(cy, by))or(ay >= max(cy, by))):\n    ans = 2\nelif (ay == by)and((cx <= min(ax, bx))or(cx >= max(ax, bx))):\n    ans = 2\nelif (ay == cy)and((bx <= min(ax, cx))or(bx >= max(ax, cx))):\n    ans = 2\nelif (cy == by)and((ax <= min(cx, bx))or(ax >= max(cx, bx))):\n    ans = 2\nelse:\n    ans = 3\nprint(ans)\n"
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
