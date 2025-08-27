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
        _SRC = "n, h, k = [int(x) for x in input().split()]\nL=[int(x) for x in input().split()]\nL = L[::-1]\np = 0\nt = 0\nwhile L:\n    if L and h-p >= L[-1]:\n        p+=L.pop()\n    if L:\n        req = L[-1]-h+p\n        inc = (req-1)//k + 1\n        t += inc\n        p -= inc*k\n        p=max(p,0)\n\nif p:\n    t += (p-1)//k + 1\n\nprint(t)\n"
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
