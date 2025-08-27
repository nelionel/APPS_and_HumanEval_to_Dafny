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
        _SRC = "import math\nimport itertools\n\n\ndef ria():\n    return [int(i) for i in input().split()]\n\n\nmx = 0\n\nsz = ria()[0]\nmx1 = 0\nmn1 = 2000000000\n\nfor i in range(sz):\n    l, r = ria()\n    mx1 = max(l, mx1)\n    mn1 = min(r, mn1)\n\nsz = ria()[0]\nmx2 = 0\nmn2 = 2000000000\n\nfor i in range(sz):\n    l, r = ria()\n    mx2 = max(l, mx2)\n    mn2 = min(r, mn2)\n#print(mx1,mn1,mx2,mn2)\nmx = max(mx, mx1 - mn2)\nmx = max(mx, mx2 - mn1)\nprint(mx)"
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
