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
        _SRC = "def f(n):\n\tleft, right = -1, n + 1\n\twhile right - left > 1:\n\t\tmid = (left + right) // 2\n\t\tx = 6 * mid * (mid + 1) // 2 + 5 * (mid + 1)\n\t\tif x > n:\n\t\t\tright = mid\n\t\telse:\n\t\t\tleft = mid\n\tif left >= 0:\n\t\tmid = left\n\t\tx = 6 * mid * (mid + 1) // 2 + 5 * (mid + 1)\n\t\tn -= x\n\treturn (n, left + 1)\n\ndef main():\n\tn = int(input())\n\tn, k = f(n)\n\tx = k\n\ty = -2 * k\n\t\n\td = [k + 1] * 6\n\td[1] -= 1\n\tdx = [1, -1, -2, -1,  1, 2]\n\tdy = [2,  2,  0, -2, -2, 0]\n\t\n\tfor i in range(6):\n\t\tx += min(d[i], n) * dx[i]\n\t\ty += min(d[i], n) * dy[i]\n\t\tn = max(0, n - d[i])\n\t\n\tprint(x, y)\n\n\nmain()\n"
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
