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
        _SRC = "def main():\n    from collections import defaultdict\n    d, m = defaultdict(list), 0\n    for i in range(1, int(input()) + 1):\n        a, b, c = sorted(map(int, input().split()))\n        d[b, c].append((a, i))\n    for (a, b), l in list(d.items()):\n        if len(l) > 1:\n            l.sort()\n            c, i = l[-1]\n            x, j = l[-2]\n            c += x\n        else:\n            c, i = l[0]\n            j = 0\n        if a > m < c:\n            m, res = a if a < c else c, (i, j)\n    print((\"2\\n%d %d\" % res) if res[1] else (\"1\\n%d\" % res[0]))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
