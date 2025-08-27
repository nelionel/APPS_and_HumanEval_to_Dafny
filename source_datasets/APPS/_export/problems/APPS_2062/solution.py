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
        _SRC = "def main():\n    input()\n    l = list(map(int, input().split()))\n    n = max(l)\n    aa = [0] * (n + 1)\n    for x in l:\n        aa[x] += 1\n    f, x = [0] * n, 0\n    for a in reversed(aa):\n        x += a\n        f.append(x)\n    f.reverse()\n    res = []\n    for i, a in enumerate(aa):\n        if a:\n            tot, a = 0, f[i]\n            for j in range(i, n + 1, i):\n                b = f[j + i]\n                tot += (a - b) * j\n                a = b\n            res.append(tot)\n    print(max(res))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
