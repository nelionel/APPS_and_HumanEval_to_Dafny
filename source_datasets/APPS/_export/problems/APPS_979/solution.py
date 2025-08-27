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
        _SRC = "from sys import stdin\ninput = stdin.readline\nn,m = map(int,input().split())\nl = list(map(int,input().split()))\nif n > m:\n\tprint(0)\nelse:\n\tres = 1\n\tfor i in range(n-1):\n\t\tfor j in range(i+1,n):\n\t\t\tres = ((res*abs(l[i]-l[j])) % m)\n\tprint(res%m)"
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
