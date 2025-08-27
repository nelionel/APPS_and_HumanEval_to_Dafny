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
        _SRC = "#!/usr/bin/env python3\n\n[n, k] = list(map(int, input().strip().split()))\nais = list(map(int, input().strip().split()))\n\nn1 = ais.count(1)\n\none_serie = [0 for _ in range(n)]\nfor i in reversed(list(range(n))):\n\tif ais[i] == 1:\n\t\tone_serie[i] = (0 if i == n - 1 else one_serie[i + 1]) + 1\n\n\nn1_head = 0\ncount = 0\n\nfor i in range(n):\n\tp = 1\n\ts = 0\n\tif i > 0 and ais[i - 1] == 1:\n\t\tn1_head += 1\n\tn1_tail = n1 - n1_head\n\tj = i\n\twhile j < n:\n\t\tif ais[j] == 1:\n\t\t\tif p % k == 0 and 1 <= p // k - s <= one_serie[j]:\n\t\t\t\tcount += 1\n\t\t\tn1_tail -= one_serie[j]\n\t\t\ts += one_serie[j]\n\t\t\tj += one_serie[j]\n\t\telse:\n\t\t\tp *= ais[j]\n\t\t\ts += ais[j]\n\t\t\tif p == s * k:\n\t\t\t\tcount += 1\n\t\t\telif p > (s + n1_tail) * k:\n\t\t\t\tbreak\n\t\t\tj += 1\n\nprint (count)\n"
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
