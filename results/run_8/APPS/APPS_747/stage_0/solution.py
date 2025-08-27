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
        _SRC = "import itertools\nimport operator\n\n\nn, x = list(map(int, str.split(input())))\na = []\nb = []\nfor _ in range(n):\n\n    t, h, m = list(map(int, str.split(input())))\n    (a if t else b).append((h, m))\n\nbest = 0\nfor ca, cb in ((a, b), (b, a)):\n\n    cx = x\n    count = 0\n    ca, cb = ca[:], cb[:]\n    while True:\n\n        available = tuple([candy for candy in enumerate(ca) if candy[1][0] <= cx])\n        if available:\n\n            i, candy = max(available, key=lambda candy: candy[1][1])\n            ca.pop(i)\n            count += 1\n            cx += candy[1]\n\n        else:\n\n            break\n\n        ca, cb = cb, ca\n\n    best = max(best, count)\n\nprint(best)\n"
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
