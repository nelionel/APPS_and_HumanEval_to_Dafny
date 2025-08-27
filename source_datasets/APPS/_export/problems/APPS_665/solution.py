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
        _SRC = "t = int(input())\nfor i in range(t):\n    n, s = [int(x) for x in input().split()]\n    a= [int(x) for x in input().split()]\n    need = -1\n    if (sum(a)) <= s:\n        print(0)\n    else:\n        for i in range(n):\n            if a[i] > need:\n                need= a[i]\n                index = i\n            if s - a[i] < 0:\n                print(index + 1)\n                break\n            s -= a[i]\n        \n"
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
