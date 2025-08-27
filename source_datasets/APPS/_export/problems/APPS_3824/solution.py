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
        _SRC = "Q = input().split(\" \")\nF = input().split(\" \")\nxQ = int(Q[0])\nyQ = int(Q[1])\nxF = int(F[0])\nyF = int(F[1])\n\nif xQ == xF:\n    print((abs(yQ-yF)+1)*2+4)\nelif yQ == yF:\n    print((abs(xQ-xF)+1)*2+4)\nelse:\n    print((abs(xQ-xF)+1)*2+(abs(yQ-yF)+1)*2)\n"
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
