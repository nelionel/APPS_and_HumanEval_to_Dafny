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
        _SRC = "n = int(input())\n\ndef pr(x):\n\tfor i in range(2, x):\n\t\tif x % i == 0:\n\t\t\treturn False\n\treturn True\n\ne = []\nfor i in range(n):\n\te += [[i, (i+1) % n]]\nx = n\nu = 0\nv = n // 2\nwhile not pr(x):\n\te += [[u, v]]\n\tx += 1\n\tu += 1\n\tv += 1\n\nprint(x)\nfor g in e:\n\tprint(g[0]+1, g[1]+1)"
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
