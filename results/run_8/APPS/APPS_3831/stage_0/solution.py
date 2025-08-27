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
        _SRC = "t = []\nl = []\nr = []\nfor _ in range(int(input())):\n\ts, g = map(int, input().split())\n\tt.append(s)\n\tl.append(s)\n\tr.append(g + s)\n\t\nfor i in range(1, len(l)):\n\tif l[i] < l[i - 1]:\n\t\tl[i] = l[i - 1] - 1\n\tif r[i] > r[i - 1]:\n\t\tr[i] = r[i - 1] + 1\n\t\t\nfor i in range(len(l) - 2, -1, -1):\n\tif l[i] < l[i + 1]:\n\t\tl[i] = l[i + 1] - 1\n\tif r[i] > r[i + 1]:\n\t\tr[i] = r[i + 1] + 1\n\nif [1 for a, b in zip(l, r) if a > b]:\n\tprint(-1)\nelse:\n\tprint(sum([b - a for a, b in zip(t, r)]))\n\tprint(' '.join(map(str, r)))"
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
