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
        _SRC = "# import sys\n# sys.stdin = open('cf591b.in')\n\nn, m = map(int, input().split())\ns = input()\n\nperm = list(range(26))\n\nv = ord('a')\n\nfor _ in range(m):\n\tss = input()\n\ti, j = (ord(ss[0]) - v, ord(ss[2]) - v)\n\tperm[i], perm[j] = perm[j], perm[i]\n\nrev = [perm.index(c) for c in range(26)]\nprint(''.join(chr(rev[ord(c) - v] + v) for c in s))"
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
