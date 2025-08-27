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
        _SRC = "n = int(input())\nout = []\ndef p(a,b,d):\n    out.append(str(a + 1 + d) + ' ' + str(b+1+d))\n\np2 = 1\nwhile 2 * p2 <= n:\n    p2 *= 2\n\nfor d in (0, n - p2):\n    bit = 1\n    while bit < p2:\n        for i in range(p2):\n            if i ^ bit > i:\n                p(i, i ^ bit, d)\n        bit *= 2\nprint(len(out))\nprint('\\n'.join(out))\n"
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
