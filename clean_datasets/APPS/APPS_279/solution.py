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
        _SRC = "v1, v2 = list(map(int, input().split()))\nt, d = list(map(int, input().split()))\nvm = [0] * t\n\nv = v1\nfor i in range(t):\n    vm[i] = v\n    v += d\n\nv = v2\nfor i in range(t - 1, -1, -1):\n    vm[i] = min(v, vm[i])\n    v += d\n\nprint(sum(vm))\n"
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
