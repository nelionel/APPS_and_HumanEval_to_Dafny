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
        _SRC = "n = int(input())\n\ndef func(v):\n    res = 0\n    if \"A\" in v: res |= 1\n    if \"B\" in v: res |= 2\n    if \"C\" in v: res |= 4\n    return res\n\ncost = [10 ** 10] * 8\ncost[0] = 0\nfor _ in range(n):\n    c, v = input().split()\n    c = int(c)\n    v = func(v)\n    for i in range(8):\n        cost[i | v] = min(cost[i | v], cost[i] + c)\n\nprint(cost[7] if cost[7] < 10 ** 10 else -1)\n"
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
