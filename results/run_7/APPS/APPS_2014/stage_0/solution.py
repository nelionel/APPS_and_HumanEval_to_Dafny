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
        _SRC = "def main():\n    n, k = tuple(map(int, input().split()))\n\n    a = [set(range(n)) for _ in range(n)]\n\n    for i in range(k):\n        p = set()\n        for j in map(int, input().split()):\n            a[j-1] -= p\n            p.add(j-1)\n\n    sa = sorted(list(range(n)), key=lambda i: len(a[i]))\n    maxx = [0] * n\n    res = 0\n    \n    for i in sa:\n        m = 1 + maxx[max(a[i], key=lambda e: maxx[e])] if a[i] else 0\n        maxx[i] = m\n        res = max(res, m)\n\n    print(res)\n\n\ndef __starting_point():\n    main()\n\n\n__starting_point()"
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
