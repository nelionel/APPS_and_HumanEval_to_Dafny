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
        _SRC = "from math import floor, ceil\nn = int(input())\narr = []\nfor i in range(n):\n    arr.append(float(input()))\nk = [floor(i) for i in arr]\ndelta = -sum(k)\nfor i in range(n):\n    if int(arr[i]) != arr[i] and delta:\n        delta -= 1\n        print(ceil(arr[i]))\n    else:\n        print(floor(arr[i]))"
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
