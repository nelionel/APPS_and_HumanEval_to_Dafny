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
        _SRC = "def check(k, aas, bs, a_rem, b_rem):\n    if a_rem + b_rem < k:\n        return False\n    a_lo = k - b_rem\n    a_hi = a_rem\n\n    rems = set()\n    rems.add(0)\n    for a, b in zip(aas, bs):\n        if a + b < k:\n            continue\n        for i in range(max(0, k - b), min(a, k) + 1):\n            rem = i % k\n            for j in list(rems):\n                rems.add((j + rem) % k)\n    for rem in rems:\n        if rem >= a_lo and rem <= a_hi:\n            return True\n    return False\n\n\nn, k = [int(x) for x in input().split()]\naas = []\nbs = []\na_total = 0\nb_total = 0\nfor i in range(n):\n    a, b = [int(x) for x in input().split()]\n    aas.append(a)\n    bs.append(b)\n    a_total += a\n    b_total += b\nans = a_total // k + b_total // k\nif check(k, aas, bs, a_total % k, b_total % k):\n    print(ans + 1)\nelse:\n    print(ans)\n"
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
