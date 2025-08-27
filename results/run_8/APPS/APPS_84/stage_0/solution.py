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
        _SRC = "from sys import stdin as cin\nfrom sys import stdout as cout\n\ndef main():\n    n = int(cin.readline())\n    o = 0\n    for x in range(9, 0, -1):\n        if 10 ** x // 2 <= n:\n            ##print(x)\n            for i in range(9):\n                q = 10 ** x * (i + 1) // 2 - 1\n                if q <= n:\n                    o += min(q, n - q)\n            print(o)\n            return\n    print(n * (n - 1) // 2)\n\nmain()\n"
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
