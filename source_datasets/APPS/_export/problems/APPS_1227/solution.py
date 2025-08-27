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
        _SRC = "import sys\nsys.setrecursionlimit(10000)\n\nn = input()\nk = int(input())\nm = {}\n\n\ndef doit(n, k):\n    if len(n) == 0:\n        return k == 0\n    d = int(n[0])\n    if (n, k) not in m:\n        ret = 0\n        for i in range(d + 1):\n            if i == d:\n                ret += doit(n[1:], k - 1 if i > 0 else k)\n            else:\n                ret += doit('9' * (len(n) - 1), k - 1 if i > 0 else k)\n        m[(n, k)] = ret\n    return m[(n, k)]\n\n\nprint((doit(n, k)))\n"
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
