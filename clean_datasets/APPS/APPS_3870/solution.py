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
        _SRC = "n, m = map(int, input().split())\nu = [[], []]\n\nfor q in range(n):\n    p, s = input().split()\n    u[p == 'ATK'].append(int(s))\n\nd, a = [sorted(q) for q in u]\nv = sorted(int(input()) for q in range(m))\nk, s = 0, sum(v)\n\ni = j = 0\nfor q in v:\n    if i < len(d) and q > d[i]:\n        s -= q\n        i += 1\n    elif j < len(a) and q >= a[j]:\n        s -= a[j]\n        j += 1\nif i + j - len(a) - len(d): s = 0\nfor q in v:\n    if k < len(a) and q >= a[k]: k += 1\n\nx = y = 0\nv.reverse()\nfor i in range(k):\n    x += a[i]\n    y += v[i]\n    s = max(s, y - x)\nprint(s)"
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
