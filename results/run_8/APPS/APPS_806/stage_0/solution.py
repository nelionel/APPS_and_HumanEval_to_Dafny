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
        _SRC = "MOD = 10**9 + 7\n\nn, l, r = list(map(int, input().split()))\n\nlr_counts = [(r-l+1)//3]*3\nfor i in range(l + sum(lr_counts), r + 1):\n    lr_counts[i % 3] += 1\n\ncur_counts = [1, 0, 0]\nfor _ in range(n):\n    new_counts = [0, 0, 0]\n    for j in range(3):\n        for k in range(3):\n            new_counts[(j + k) % 3] += cur_counts[j] * lr_counts[k]\n\n    for j in range(3):\n        cur_counts[j] = new_counts[j] % MOD\n\n\nprint(cur_counts[0])\n\n\n"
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
