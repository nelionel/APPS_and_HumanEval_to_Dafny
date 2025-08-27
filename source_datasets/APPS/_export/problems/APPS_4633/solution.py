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
        _SRC = "import sys\n\n\ndef read_int():\n    return int(sys.stdin.readline())\n\n\ndef read_ints():\n    return list(map(int, sys.stdin.readline().split(' ')))\n\n\nt = read_int()\nfor case_num in range(t):\n    n, s = read_ints()\n    a = [0] + [int(i) for i in str(n)]\n    ds = sum(a)\n    cost = 0\n    idx = len(a) - 1\n    radix = 1\n    while ds > s:\n        if a[idx] > 0:\n            cost += (10 - a[idx]) * radix\n            ds -= a[idx]\n            a[idx] = 0\n            ds += 1\n            a[idx - 1] += 1\n            i = idx - 1\n            while a[i] >= 10:\n                a[i - 1] += 1\n                a[i] -= 10\n                ds -= 9\n                i -= 1\n        radix *= 10\n        idx -= 1\n    print(cost)\n"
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
