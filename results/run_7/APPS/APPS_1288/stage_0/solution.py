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
        _SRC = "n, k = map(int,input().split())\nlo = 0#Imposs\nhi = 10 ** 9#Poss\n\n\nl = list(map(int, input().split()))\n\nwhile hi - lo > 1:\n    test = lo + (hi - lo)//2\n\n    odd = 0\n    skip = False\n\n    for v in l:\n        if skip:\n            skip = False\n            odd += 1\n        else:\n            if v <= test:\n                odd += 1\n                skip = True\n\n    even = 0\n    skip = True\n\n    for v in l:\n        if skip:\n            skip = False\n            even += 1\n        else:\n            if v <= test:\n                even += 1\n                skip = True\n\n    if odd >= k or even >= k:\n        hi = test\n    else:\n        lo = test\n\nprint(hi)"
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
