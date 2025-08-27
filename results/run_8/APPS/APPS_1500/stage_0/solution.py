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
        _SRC = "n, k = list(map(int, input().split()))\nx = list(map(int, input().split()))\n\nro = list(x[i] - x[i - 1] for i in range(1, n))\n\nif max(x[i] - x[i - 1] for i in range(1, n)) > k:\n    print(-1)\n\nelse:\n    ans = 1\n    r = 0\n\n    for el in ro:\n        r += el\n\n        if r > k:\n            ans += 1\n            r = el\n\n    print(ans)\n"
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
