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
        _SRC = "n, k, x = list(map(int, input().split()))\nrangers = list(map(int, input().split()))\n\nfor i in range(min(k, 8 + k%4)):\n    rangers.sort()\n    rangers = [ rangers[i] if i%2 else rangers[i]^x for i in range(n)]\n#    print(rangers)      \n\nrangers.sort()\nprint(rangers[-1], rangers[0])\n"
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
