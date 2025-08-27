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
        _SRC = "n = int(input())\ns = input()\ntab = []\ncount = 1\nfor i in range(1, n):\n\tif s[i] == s[i-1]:\n\t\tcount += 1\n\telse:\n\t\tif count > 0:\n\t\t\ttab.append(count)\n\t\tcount = 1\nif count > 0:\n\ttab.append(count)\ndis = 0\nk = len(tab)\nif k == 0 or k == 1:\n\tdis = 0\nelse:\n\tdis += tab[1]\n\tdis += tab[-2]\n\tdis -= (k-1)\n\tfor i in range(1, k - 1):\n\t\tdis += tab[i-1]\n\t\tdis += tab[i+1]\nprint(n*(n-1)//2 - dis)"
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
