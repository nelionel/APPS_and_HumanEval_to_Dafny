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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    r1 = list(map(int, input().split()))\n    m = int(input())\n    r2 = list(map(int, input().split()))\n    o11 = sum(t % 2 for t in r1) # Counts odd number\n    o12 = n - o11\n    o21 = sum(t % 2 for t in r2) # Counts odd number\n    o22 = m - o21\n    print (o11 * o21 + o12 * o22)"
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
