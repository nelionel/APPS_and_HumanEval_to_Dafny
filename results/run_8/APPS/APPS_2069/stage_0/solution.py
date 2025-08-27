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
        _SRC = "def main():\n    from sys import stdin\n    n, m = list(map(int, input().split()))\n    n += 1\n    aa, pos, duo = [0] * n, [0] * n, [0] * n\n    for i, a in enumerate(map(int, input().split()), 1):\n        aa[i] = a\n        pos[a] = i\n    for s in stdin.read().splitlines():\n        x, y = list(map(int, s.split()))\n        px, py = pos[x], pos[y]\n        if px > py:\n            if duo[x] < py:\n                duo[x] = py\n        else:\n            if duo[y] < px:\n                duo[y] = px\n    res = mx = 0\n    for i, a in enumerate(aa):\n        if mx < duo[a]:\n            mx = duo[a]\n        res += i - mx\n    print(res)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
