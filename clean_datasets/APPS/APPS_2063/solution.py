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
        _SRC = "def main():\n    from collections import defaultdict\n    def f(x):\n        inc = [0 for i in range(n + w)]\n        cur_inc = 0\n        days = m\n        for i, v in enumerate(arr):\n            cur_inc -= inc[i]\n            v += cur_inc\n            if x - v > days:\n                return False\n            if x > v:\n                cur_inc += x - v\n                days -= x - v\n                inc[i + w] += x - v\n        return True\n    \n    \n    n, m, w = [int(i) for i in input().split()]\n    arr = [int(i) for i in input().split()]\n    \n    left, right = min(arr), max(arr) + m + 1\n    while right - left > 1:\n        middle = (left + right) // 2\n        if f(middle):\n            left = middle\n        else:\n            right = middle\n    \n    print(left)\n\n\nmain()\n"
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
