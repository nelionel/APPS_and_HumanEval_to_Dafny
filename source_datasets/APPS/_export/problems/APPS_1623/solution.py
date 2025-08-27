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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n    \n    n, l, r = map(int, input().split())\n    \n    mi = 0\n    curr = 1 << l - 1\n    for i in range(n):\n        mi += curr\n        if curr != 1:\n            curr >>= 1\n    \n    ma = 0\n    curr = 1\n    for i in range(n):\n        ma += curr\n        if curr != 1 << r - 1:\n            curr <<= 1\n    \n    print(mi, ma)\n    \n    return 0\n\nmain()"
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
