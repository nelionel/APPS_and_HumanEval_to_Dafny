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
        _SRC = "n, s = [int(x) for x in input().split()]\n\nts = []\nfor _ in range(n):\n    h, m = [int(x) for x in input().split()]\n    ts.append(h * 60 + m)\n\nif ts[0] >= s + 1:\n    print(0, 0)\n    return\n\ndiffs =  [y - x for x, y in zip(ts, ts[1:])]\n\nfor i, diff in enumerate(diffs):\n    if diff >= 2 * s + 2:\n        break\nelse:\n    i = len(ts) - 1\n\nt = ts[i] + s + 1\nprint(t // 60, t % 60)\n"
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
