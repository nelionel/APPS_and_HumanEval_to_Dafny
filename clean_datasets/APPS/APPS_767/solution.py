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
        _SRC = "import sys\n\nn, z = list(map(int, sys.stdin.readline().strip().split()))\nx = list(map(int, sys.stdin.readline().strip().split()))\nx.sort()\n\ni = 0\nj = n // 2\nc = 0\nwhile j < n and i < n // 2:\n    if x[j] - x[i] >= z:\n        i = i + 1\n        j = j + 1\n        c = c + 1\n    else:\n        j = j + 1\n\nprint(c)"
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
