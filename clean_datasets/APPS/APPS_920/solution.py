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
        _SRC = "L = lambda: list(map(int, input().split()))\nI = lambda: int(input())\n\nn, t = I(), [L() for i in range(4)]\np = [min(i[0], i[1]) + min(i[2], i[3]) for i in t]\nx = min(p)\nif x > n: print(-1)\nelse:\n    k = p.index(x)\n    p = min(t[k][0], t[k][1])\n    print(k + 1, p, n - p)"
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
