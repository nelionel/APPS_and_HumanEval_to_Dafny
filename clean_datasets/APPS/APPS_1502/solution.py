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
        _SRC = "f=lambda a:(a+1)%2\n\nn=int(input())\na=list(map(int, bin(n)[2:].zfill(4)[::-1]))\na[3]=f(a[3])\nif (a[3]): a[2]=f(a[2])\nif a[3] and a[2]: a[1]=f(a[1])\nif a[3] and a[2] and a[1]: a[0]=f(a[0])\n\nprint (int(\"\".join(map(str, a))[::-1], 2))"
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
