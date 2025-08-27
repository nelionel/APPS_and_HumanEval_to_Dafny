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
        _SRC = "import sys\n\ndef read_int():\n    return int(input())\n\ndef read_ints():\n    return [int(x) for x in input().split()]\n\nn = read_int()\nk = read_int()\na = read_int()\nb = read_int()\n\ncost = 0\n\nif k == 1:\n    cost = (n - 1) * a\nelse:\n    while n != 1:\n        if n % k == 0:\n            if b < (n - n // k) * a:\n                cost += b\n            else:\n                cost += (n - n // k) * a\n            n = n // k\n        else:\n            cost += (n % k) * a\n            n -= n % k\n            if n == 0:\n                n += 1\n                cost -= a\n\nprint(cost)\n"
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
