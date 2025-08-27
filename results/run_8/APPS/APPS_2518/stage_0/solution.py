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
        _SRC = "import heapq\n\nn, a, b = map(int, input().split())\nh = []\nfor i in range(n):\n    h.append(int(input()))\nac = (max(h) - 1) // b + 1\nwa = 0\nwhile ac - wa > 1:\n    wj = (ac + wa) // 2\n    num = 0\n    for i in range(n):\n        num += max((h[i] - b * wj - 1) // (a - b) + 1, 0)\n    if num <= wj:\n        ac = wj\n    else:\n        wa = wj\nprint(ac)"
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
