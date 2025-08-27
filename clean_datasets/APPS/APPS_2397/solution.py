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
        _SRC = "n, k = map(int, input().split())\na    = list(map(int, input().split()))\na    = a[::-1]\ns    = [a[0]]\nS    = 0\n\nfor x in a[1:]:\n    s.append(s[-1]+x)\n\nS   += s[-1]\ns.pop()\nk   -= 1\ns   = sorted(s)\n\ni=0\nwhile i<=k-1:\n    S += s.pop()\n    i += 1\nprint(S)    "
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
