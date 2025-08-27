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
        _SRC = "def ii():\n    return int(input())\ndef mi():\n    return map(int, input().split())\ndef li():\n    return list(mi())\n\ndef pre(x, y):\n    w = x * (y // 2) + (y % 2) * (x + 1) // 2\n    b = x * (y // 2) + (y % 2) * x // 2\n    assert w + b == x * y\n    return w\n\ndef count(x1, y1, x2, y2):\n    w = pre(x2, y2) + pre(x1 - 1, y1 - 1) - pre(x2, y1 - 1) - pre(x1 - 1, y2)\n    b = (x2 - x1 + 1) * (y2 - y1 + 1) - w\n    return w, b\n\nfor t in range(ii()):\n    n, m = mi()\n    x1, y1, x2, y2 = mi()\n    x3, y3, x4, y4 = mi()\n    w = pre(m, n)\n    b = m * n - w\n    # white spill\n    wc, bc = count(x1, y1, x2, y2)\n    w -= wc\n    b -= bc\n    w += (x2 - x1 + 1) * (y2 - y1 + 1)\n    # black spill\n    if max(x1, x3) <= min(x2, x4) and max(y1, y3) <= min(y2, y4):\n        x5 = max(x1, x3)\n        y5 = max(y1, y3)\n        x6 = min(x2, x4)\n        y6 = min(y2, y4)\n        w -= (x6 - x5 + 1) * (y6 - y5 + 1)\n        wc, bc = count(x5, y5, x6, y6)\n        w += wc\n        b += bc\n    wc, bc = count(x3, y3, x4, y4)\n    w -= wc\n    b -= bc\n    b += (x4 - x3 + 1) * (y4 - y3 + 1)\n    print(w, b)"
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
