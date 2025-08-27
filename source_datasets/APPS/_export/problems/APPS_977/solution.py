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
        _SRC = "import sys\nfrom bisect import bisect_right as br\ninput = sys.stdin.readline\nn, p = map(int, input().split())\na = list(map(int, input().split()))\na.sort()\ntable = [0] * (10 ** 5 + 1)\nfor x in range(10 ** 5 + 1):\n  r = br(a, x)\n  table[x] = r\nres = []\n#print(table[: 100])\nfor x in range(1, 2001):\n  t = 1\n  q = x + 0\n  for i in range(n):\n    t *= max(0, table[q] - i)\n    t %= p\n    q += 1\n  if t % p: res.append(x)\nprint(len(res))\nprint(*res)"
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
