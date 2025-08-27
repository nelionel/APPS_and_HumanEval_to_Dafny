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
        _SRC = "#!/usr/bin/env python\n\nn = int(input())\n\ndef g1(n, p): \n    ''' \n    How many times can n! be divided by p?\n    '''\n    if n == 0:\n        return 0\n    return n//p + g1(n//p, p)\n\ndef g2(n, p): \n    ''' \n    How many times can n!! be divided by p?\n    '''\n    if n%2 == 1:\n        return g1(n, p) - g2(n-1, p)\n\n    res = g1(n//2, p)\n    if p == 2:  \n        res += n//2\n    return res \n\nans = min(g2(n, 5), g2(n, 2)) \nprint(ans)\n"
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
