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
        _SRC = "import itertools\n\nunfold = itertools.chain.from_iterable\n\nspeedup = 400000\n\ndef jumps(a):\n    d = speedup\n    while d < a - 1:\n        c = (a + d - 1) // d\n        d = (a + c - 2) // (c - 1)\n        yield d\n\n\ndef calc(d):\n    return sum(d - 1 - (i - 1) % d for i in a)\n\ndef ans():\n    for d, pd in zip(D, D[1:]):\n        d -= 1\n        cd = calc(d)\n        if cd <= k:\n            return d\n        if d == pd:\n            continue\n        cpd = calc(pd)\n        if d - pd >= (cd - k) * (d - pd) / (cd - cpd):\n            return d - (cd - k) * (d - pd) / (cd - cpd)\n    return 1\n\nn, k = map(int, input().split())\na = list(map(int, input().split()))\nspeedup = min(speedup, 2 * int(max(a) ** 0.5))\n\nD = sorted(set(range(1, speedup + 1)).union([max(a) + k + 1]).union(set(\n    unfold(map(jumps, a)))), reverse=True)\n    \nprint('%d' % ans())"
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
