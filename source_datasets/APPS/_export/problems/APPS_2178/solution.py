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
        _SRC = "n = int(input())\na = list(map(int, input().split()))[::-1]\nb = list(map(int, input().split()))\nans = [0] * n\nmarked = [True] * (n + 1)\nfor i in range(n):\n    if marked[b[i]]:\n        while True:\n            marked[a[-1]] = False\n            ans[i] += 1\n            if a[-1] == b[i]:\n                a.pop()\n                break\n            a.pop()\n    else:\n        continue\nprint(*ans)"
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
