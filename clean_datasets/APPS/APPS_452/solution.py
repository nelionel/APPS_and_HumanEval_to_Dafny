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
        _SRC = "#!/usr/bin/env python3\n\nfrom fractions import Fraction\n\ndef __starting_point():\n    p, q = list(map(int, input().split()))\n    n = int(input())\n    l = list(map(int, input().split()))\n\n    f = Fraction(l[-1], 1)\n\n    for x in l[-2::-1]:\n        f = 1 / f\n        f += x\n\n    print([\"NO\", \"YES\"][f == Fraction(p, q)])\n\n\n\n__starting_point()"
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
