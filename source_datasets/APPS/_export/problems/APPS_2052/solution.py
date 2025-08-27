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
        _SRC = "\nw, l = [int(i) for i in input().split(' ')]\narr = [int(i) for i in input().split(' ')]\n\ncummulative = [0 for i in range(len(arr) + 1)]\nfor i in range(len(arr)):\n    cummulative[i+1] = cummulative[i] + arr[i]\n\nmin_cut = 1000000009\n\nfor i in range(w - l):\n    cut = cummulative[i + l] - cummulative[i]\n    if cut < min_cut:\n        min_cut = cut\n\nprint(min_cut)\n"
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
