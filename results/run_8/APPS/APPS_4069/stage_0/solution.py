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
        _SRC = "x, k, d = map(int, input().split())\nif x < 0:\n    x *= -1\ncnt = min(k, x//d+1)\nx -= cnt * d\nif abs(x) < x+d:\n    x += d\n    cnt -= 1\n    x -= d * ((k-cnt)%2)\nelse:\n    x += d * ((k-cnt)%2)\nprint(abs(x))"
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
