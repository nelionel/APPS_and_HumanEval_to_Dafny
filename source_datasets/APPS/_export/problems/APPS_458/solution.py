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
        _SRC = "a, b, c = list(map(int, input().split()))\nans = []\nfor sum in range(1, 200):\n    x = b * sum ** a + c\n    if x <= 0 or x >= 10 ** 9:\n        continue\n    summ = 0\n    for aa in str(x):\n        summ += int(aa)\n    if sum == summ:\n        ans.append(x)\nprint(len(ans))\nprint(*ans)\n"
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
