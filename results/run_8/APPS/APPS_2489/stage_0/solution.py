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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nMAX = 10 ** 6 + 5\ncnt = [0] * MAX\nok = [True] * MAX\nfor x in a:\n    cnt[x] += 1\nans = 0\nfor i in range(1, MAX):\n    if cnt[i] > 0:\n        for j in range(i * 2, MAX, i):\n            ok[j] = False       \n        if ok[i] and cnt[i] == 1:\n            ans += 1\nprint(ans)"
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
