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
        _SRC = "import sys\n\nn, q = map(int, sys.stdin.readline().rstrip().split())\nfor _ in range(q):\n    x, y = map(int, sys.stdin.readline().rstrip().split())\n    x, y = x-1, y-1\n    \n    if (x+y)%2 == 0:\n        res = 1\n        res += x//2 * n\n        res += x%2 * ((n+1)//2)\n        res += y//2\n\n        print(res)\n    else:\n        res = (n*n+1)//2+1\n        res += x//2 * n\n        res += x%2 * ((n)//2)\n        res += y//2\n\n        print(res)"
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
