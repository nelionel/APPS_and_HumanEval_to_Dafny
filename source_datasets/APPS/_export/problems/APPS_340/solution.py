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
        _SRC = "def ii():\n    return int(input())\ndef mi():\n    return list(map(int, input().split()))\ndef li():\n    return list(mi())\nMX = 10 ** 5\n\nn = ii()\nfac = 2\npr = []\nwhile fac * fac <= n:\n    c = 0\n    while n % fac == 0:\n        c += 1\n        n //= fac\n    if c:\n        pr.append((fac, c))\n    fac += 1\nif n > 1:\n    pr.append((n, 1))\nif pr:\n    mx = max(e for p, e in pr)\n    mn = min(e for p, e in pr)\n    mx2 = 1\n    cnt = 0\n    while mx2 < mx:\n        mx2 *= 2\n        cnt += 1\n    ans = cnt + int(mn != mx2)\n    pdt = 1\n    for p, e in pr:\n        pdt *= p\nelse:\n    pdt, ans = 1, 0\nprint(pdt, ans)\n"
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
