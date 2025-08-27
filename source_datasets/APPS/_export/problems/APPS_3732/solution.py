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
        _SRC = "k = 0\nx, y, m = map(int, input().split())\nif (y < x):\n    x, y = y, x\nif (y >= m):\n    print(0)\nelse:\n    if (x <= 0) and (y <= 0):\n        print(-1)\n    else:\n        if (x <= 0) and (y > 0):\n            if (abs(x) % y > 0):\n                k += abs(x) // y + 1\n            else:\n                k += abs(x) // y\n            x = x + y * k\n        a = 0\n        b = 1\n        c = 0\n        while (c < 5000000000000000000):\n            if (a * x + b * y >= m):\n                print(k)\n                break\n            c = a + b\n            a = b\n            b = c\n            k += 1\n        if (c >= 5000000000000000000):\n            print(-1)"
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
