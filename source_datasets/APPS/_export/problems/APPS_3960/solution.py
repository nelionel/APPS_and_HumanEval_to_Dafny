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
        _SRC = "n = int(input())\nl = tuple(map(int, input().split()))\n\na = []\nfor i in range(n - 1):\n    a.append(abs(l[i] - l[i + 1]))\n\nev = [(a[i] if i % 2 == 0 else -a[i]) for i in range(n - 1)]\nod = [-i for i in ev]\nod[0] = 0\n\ndp = [ev[0]]\nst = [\"ev\"]\n\n# print(a)\n# print(ev)\n# print(od)\n\nvmax = dp[0]\n\nevsum = evans = 0\nodsum = odans = 0\n\nfor i in range(0, n - 1):\n    evsum += ev[i]\n    odsum += od[i]\n    evans = max(evsum, evans)\n    odans = max(odsum, odans)\n    if evsum < 0 and i % 2 == 1:\n        evsum = 0\n    if odsum < 0 and i % 2 == 0:\n        odsum = 0\n\n# print(evans, odans)\n\nprint(max(evans, odans))\n"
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
