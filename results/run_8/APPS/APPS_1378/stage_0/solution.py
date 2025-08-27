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
        _SRC = "n = int(input())\na = input().split()\nfor i in range(n):\n    a[i] = int(a[i])\nb = []\nfor i in range(0, n-1):\n    b.append((a[i]-(n-a[i+1]), i))\nb.append((a[n-1]-(n-a[0]), n-1))\nb = sorted(b)\nans = n*[0]\nfor i in range(n):\n    # the line segment at index b[i][1]\n    ans[b[i][1]] = i\nfor i in range(n):\n    print(ans[i], end = ' ')\n"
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
