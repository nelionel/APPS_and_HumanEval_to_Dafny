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
        _SRC = "import sys\nfrom math import *\n\ndef minp():\n\treturn sys.stdin.readline().strip()\n\ndef mint():\n\treturn int(minp())\n\ndef mints():\n\treturn map(int, minp().split())\n\nn = mints()\na = list(mints())\na.sort()\np = -1\nc = -1\nb = []\nfor i in range(len(a)):\n\tif a[i] != p:\n\t\tif c != -1:\n\t\t\tb.append((c, p))\n\t\tc = 1\n\t\tp = a[i]\n\telse:\n\t\tc += 1\nif c != -1:\n\tb.append((c, p))\nb.sort(reverse=True)\np = -1\nr = 0\nfor i in range(len(b)):\n\tif p == -1:\n\t\tp = b[i][0]\n\telse:\n\t\tp = min(p//2,b[i][0])\n\tif p != 0:\n\t\tr = max(r, p*((2**(i+1))-1))\nprint(r)"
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
