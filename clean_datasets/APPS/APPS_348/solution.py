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
        _SRC = "n,m,L,R = list(map(int,input().split()))\np = 998244353*2\npp = p//2\n#liczba pokryc n x m ze jest parzyscie wiele zer albo parzyscie wiele jedynek\ndef pow(a,w):\n\twyn = 1\n\tmn = a\n\twhile w > 0:\n\t\tif w%2 == 1:\n\t\t\twyn = (wyn * mn)%p\n\t\tmn = (mn*mn)%p\n\t\tw //= 2\n\treturn wyn\ndupsko = pow((R-L+1), m*n)\nif L == R:\n\tprint(1)  \nelse:\n\tif (m*n)%2 == 1:\n\t\tprint(dupsko%pp)\n\telse:\n\t\tprint((dupsko - dupsko//2)%pp)\n"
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
