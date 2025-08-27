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
        _SRC = "import sys\nfrom math import *\n\ndef minp():\n\treturn sys.stdin.readline().strip()\n\ndef mint():\n\treturn int(minp())\n\ndef mints():\n\treturn map(int, minp().split())\n\nn, m = mints()\na = list(minp())\nx = 0\nt = 0\nd = 1\nfor i in range(n-1):\n\tb = list(minp())\n\tl = x\n\tr = x\n\twall = 0\n\twhile True:\n\t\tt += 1\n\t\tif b[x] == '.':\n\t\t\tbreak\n\t\tif x + d == m or x + d < 0 or a[x+d] == '#':\n\t\t\twall += 1\n\t\t\td = -d\n\t\t\tif wall == 2:\n\t\t\t\tprint(\"Never\")\n\t\t\t\treturn\n\t\telif a[x+d] == '+':\n\t\t\twall = 0\n\t\t\ta[x+d] = '.'\n\t\t\td = -d\n\t\telif l <= x+d and x+d <= r:\n\t\t\tif d == 1:\n\t\t\t\tt += r-x-1\n\t\t\t\tx = r\n\t\t\telse:\n\t\t\t\tt += x-l-1\n\t\t\t\tx = l\n\t\telse:\n\t\t\tx += d\n\t\t\tr = max(r,x)\n\t\t\tl = min(l,x)\n\ta, b = b, a\nprint(t)"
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
