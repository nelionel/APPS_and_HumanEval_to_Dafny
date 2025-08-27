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
        _SRC = "def main():\n    n = int(input())\n    a = [int(i) for i in input().split()]\n    \n    cnt = 0\n    mi = 10 ** 9\n    for i in a:\n        if i % 2 == 1:\n            cnt ^= 1\n            mi = min(mi, i)\n    \n    if not cnt:\n        mi = 0\n    print(sum(a) - mi)\n    \n    \nmain()"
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
