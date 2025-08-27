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
        _SRC = "from sys import stdin\n\n\nn, k = list(map(int, input().split()))\nour = list(map(int, input().split()))\ncap = set(map(int, input().split()))\nres = 0\nsum_b = sum(our)\nfor elem in cap:\n    sum_b -= our[elem - 1]\n    res += sum_b * our[elem - 1]\nfor i in range(len(our)):\n    if (i + 1) not in cap and (i + 1) % n + 1 not in cap:\n        res += our[i] * our[(i + 1) % n]\nprint(res)\n"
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
