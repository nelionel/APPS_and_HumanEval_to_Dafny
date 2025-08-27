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
        _SRC = "from string import ascii_lowercase\n\nt = int(input())\n\nfor _ in range(t):\n    n, m = [int(x) for x in input().split()]\n\n    s = input()\n    count = {x : 0 for x in ascii_lowercase}\n    errors = [int(x) for x in input().split()]\n\n    errors = sorted(errors)\n\n    e_idx = 0\n    for j, c in enumerate(s):\n        while e_idx < m and errors[e_idx] <= j:\n            e_idx += 1\n        count[c] += (m - e_idx) + 1\n\n    print(*[count[c] for c in ascii_lowercase])\n"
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
