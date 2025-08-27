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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n\tn, m = map(int, input().split())\n\n\ta = list(map(int, input().split()))\n\n\tif n <= 2:\n\t\tprint(-1)\n\t\tcontinue\n\tif m < n:\n\t\tprint(-1)\n\t\tcontinue\n\n\tcost = 0\n\tedges = []\n\tfor i in range(n):\n\t\tedges.append((i+1, (i+1)%n + 1))\n\t\tcost += 2 * a[i]\n\n\ts = sorted(range(n), key=lambda i: a[i])\n\n\tfor i in range(m-n):\n\t\tedges.append((s[0]+1, s[1]+1))\n\t\tcost += a[s[0]] + a[s[1]]\n\n\tprint(cost)\n\tfor u, v in edges:\n\t\tprint(u, v)"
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
