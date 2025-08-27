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
        _SRC = "n, a, b = map(int, input().split())\nmod = 10**9+7\n\nx = 1\nd = [2]\nm = n\nfor i in range(30):\n    if m&1:\n        x *= d[-1]\n        x %= mod\n    m >>= 1\n    d.append(d[-1]**2%mod)\n\nl = n\ninverse = [0, 1]\ng = [1, 1]\nfor i in range(2, 4**9):\n    if i == a+1:\n        x -= l*g[-1]%mod\n    if i == b+1:\n        x -= l*g[-1]%mod\n        break\n    l *= n-i+1\n    l %= mod\n    inverse.append((-inverse[mod%i]*(mod//i))%mod)\n    g.append(g[-1]*inverse[-1]%mod)\n\nprint((x-1)%mod)"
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
