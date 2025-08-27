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
        _SRC = "s = input()\nh = int(s[:2])\nm = int(s[3:])\n\ndef ispalin(h, m):\n    s = \"%02d:%02d\"%(h,m)\n    return s == s[::-1]\n\nfor d in range(999999):\n    if ispalin(h, m):\n        print(d)\n        break\n    m+= 1\n    if m == 60:\n        h = (h+1)%24\n        m = 0\n"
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
