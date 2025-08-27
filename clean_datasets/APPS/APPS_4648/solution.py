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
        _SRC = "for testcase in range(int(input())):\n    n = int(input())\n    cnt2, cnt3 = 0, 0\n    while n % 2 == 0:\n        n //= 2\n        cnt2 += 1\n    while n % 3 == 0:\n        n //= 3\n        cnt3 += 1\n\n    if n > 1 or cnt3 < cnt2:\n        print(-1)\n        continue\n\n    print(2 * cnt3 - cnt2)\n"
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
