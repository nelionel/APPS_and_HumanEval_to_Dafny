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
        _SRC = "N = int(input())\nCheck = False\nSum = 0\nSum_l, Sum_r = 0, 0\nfor i in range(N):\n    x, y = list(map(int, input().split()))\n    Sum_l += x\n    Sum_r += y\n    Sum += x + y\n    if (x % 2 + y % 2) % 2:\n        Check = True\nif Sum % 2:\n    print(-1)\nelif Sum_l % 2:\n    if not Check:\n        print(-1)\n    else:\n        print(1)\nelif Sum_l % 2 == 0:\n    print(0)\n"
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
