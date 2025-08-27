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
        _SRC = "def s(arr):\n    arr2 = arr[:]\n    arr2.sort()\n    return arr == arr2\n\nx = int(input())\ny = list(map(int, input().split(' ')))\nwhile (not s(y)):\n    for i in range(x-1):\n        if y[i] > y[i+1]:\n            print(i+1, i+2)\n            y[i], y[i+1] = y[i+1], y[i]\n    \n"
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
