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
        _SRC = "3\n\nn = int(input())\na = [0] + list(map(int, input().split()))\nif len(a) < 3 or n % 2 == 0:\n    print(-1)\nelse:\n    ans = 0\n    for x in range(n // 2, 0, -1):\n        d = max(0, a[2 * x], a[2 * x + 1])\n        ans += d\n        a[x] -= d\n    print(ans + max(0, a[1]))\n"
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
