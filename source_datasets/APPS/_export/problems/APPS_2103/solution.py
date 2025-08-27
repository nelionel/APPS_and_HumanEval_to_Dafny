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
        _SRC = "n = int(input())\na = tuple(map(int, input().split()))\nsa = set(a)\nsan = set()\nmin_not_in = 0\nprev = 0\nans = [0] * n\nfor i in range(n):\n    cur = a[i]\n    if cur == prev:\n        while min_not_in in sa:\n            min_not_in += 1\n        ans[i] = min_not_in\n        sa.add(min_not_in)\n        san.add(min_not_in)\n    else:\n        ans[i] = prev\n        sa.add(prev)\n        san.add(prev)\n        while prev in san:\n            prev += 1\n        if cur != prev:\n            print(-1)\n            break\nelse:\n    print(*ans)\n"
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
