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
        _SRC = "#!/usr/bin/env python3\n\nfrom collections import Counter\n\nn = int(input())\nh_u = tuple(map(int, input().split()))\nh_s = sorted(h_u)\n\ni = 0\na = Counter()\nb = Counter()\n\nnum_partitions = 0\n\nfor i in range(n):\n  a[h_u[i]] += 1\n  b[h_s[i]] += 1\n\n  if (a == b):\n    num_partitions += 1\n    a = Counter()\n    b = Counter()\n\nprint(num_partitions)"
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
