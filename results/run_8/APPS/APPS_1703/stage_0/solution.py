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
        _SRC = "n = int(input())\n\nfrom collections import defaultdict\n\nfirst = defaultdict(int)\nsecond = defaultdict(int)\nfor _ in range(n):\n    s = input().strip()\n    count = 0\n    min_count = 0\n    for c in s:\n        if c == '(': count += 1\n        else: count -= 1\n        min_count = min(count, min_count)\n    if min_count >= 0: first[count] += 1\n    if count == min_count: second[count] += 1\n\nres = 0\nfor k, v in list(first.items()):\n    res += v * second[-k]\n\nprint(res)\n"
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
