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
        _SRC = "import sys\n\nn = int(input())\np = [int(i) for i in input().split()]\nb = [int(i) for i in input().split()]\n\nans = 0\nnum_cycles = 0\nchecked = set()\n\nfor i in range(n):\n    if i in checked:\n        continue\n\n    checked.add(i)\n\n    nxt = p[i] - 1\n\n    while nxt != i:\n        checked.add(nxt)\n        nxt = p[nxt] - 1\n\n    num_cycles += 1\n\nans += num_cycles if num_cycles != 1 else 0\nans += (sum(b) % 2) == 0\n\nprint(ans)"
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
