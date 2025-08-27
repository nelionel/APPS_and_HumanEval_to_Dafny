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
        _SRC = "import sys\n\ninp = sys.stdin\n#inp = open('input.txt', 'r')\n\nn = int(inp.readline())\na = list(map(int, inp.readline().split()))\n\n\nbest = [0, 0, 0]\nfor i in range(n):\n    nx_best = [0, 0, 0]\n    if a[i] in (1, 3):\n        nx_best[1] = max(best[0], best[2]) + 1\n    if a[i] in (2, 3):\n        nx_best[2] = max(best[0], best[1]) + 1\n    nx_best[0] = max(best)\n\n    best = nx_best[:]\n\nprint(n - max(best))\n"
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
