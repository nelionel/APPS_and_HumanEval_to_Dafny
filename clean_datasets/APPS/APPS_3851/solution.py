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
        _SRC = "ii = lambda: int(input())\nmi = lambda: map(int, input().split())\nli = lambda: list(mi())\nfrom math import gcd\n\nn, k = mi()\na, b = mi()\ns = n * k\n\nmn, mx = 10 ** 15, -1\n\ndef solve(start):\n    nonlocal mn, mx\n    for i in range(n):\n        bef = k * i - b\n        l = (bef - start) % s\n        turns = s // gcd(s, l)\n        mn = min(mn, turns)\n        mx = max(mx, turns)\n        aft = k * i + b\n        l = (aft - start) % s\n        turns = s // gcd(s, l)\n        mn = min(mn, turns)\n        mx = max(mx, turns)\n\nsolve(a)\nsolve(s - a)\nprint(mn, mx)"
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
