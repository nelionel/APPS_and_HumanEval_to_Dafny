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
        _SRC = "def main():\n\tp, k = list(map(int, input().split()))\n\ts = 1\n\tm = pow(10,9)+7\n\tif k == 0:\n\t\ts = pow(p,p-1,m)\n\telif k == 1:\n\t\ts = pow(p,p,m)\n\telse:\n\t\to = 1\n\t\tn = k\n\t\twhile n != 1:\n\t\t\tn = k*n %p\n\t\t\to += 1\n\t\tc = (p-1)//o\n\t\ts = pow(p,c,m)\n\tprint(s%m)\nmain()\n"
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
