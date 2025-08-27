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
        _SRC = "rest, people = map(int, input().split())\ntypes = list(map(int, input().split()))\na = dict()\nfor elem in types:\n    if elem in a:\n        a[elem] += 1\n    else:\n        a[elem] = 1\nmaximum = 0\nfor key in a:\n    if a[key] > maximum:\n        maximum = a[key]\nneeded = maximum\nwhile needed % people != 0:\n    needed += 1\nans = 0\nfor key in a:\n    ans += needed - a[key]\nprint(ans)"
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
