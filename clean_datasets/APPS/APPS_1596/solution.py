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
        _SRC = "from itertools import groupby\n\ns = input()\nn = len(s)\n\nif \"w\" in s or \"m\" in s:\n\tprint(\"0\")\n\treturn\n\nmod = 10**9+7\nfib = [1, 1]\nfor i in range(2, n+1):\n\tfib.append((fib[-1]+fib[-2])%mod)\n\nres = 1\n\nfor k, g in groupby(s):\n\tif k==\"u\" or k==\"n\":\n\t\tl = len(list(g))\n\t\tres *= fib[l]\n\t\tres %= mod\n\nprint(res)"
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
