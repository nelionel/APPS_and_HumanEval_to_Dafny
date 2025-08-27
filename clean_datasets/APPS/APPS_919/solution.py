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
        _SRC = "n, k = map(int, input().split())\ns = sorted(list(input()))\nprev = 0\nw = 0\nfor el in s:\n\tif k == 0:\n\t\tbreak\n\tif ord(el) >= prev + 2:\n\t\tk -= 1\n\t\tw += ord(el) - ord('a') + 1\n\t\tprev = ord(el)\nif k == 0:\n\tprint(w)\nelse:\n\tprint(-1)"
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
