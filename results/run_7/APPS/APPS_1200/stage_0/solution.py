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
        _SRC = "def gcd(a, b):\n    if(a==0):\n        return b\n    return gcd(b%a, a)    \n\nn=int(input())\nv=list(map(int,input().split()))\nv.sort()\nans=v[1]-v[0]\nfor i in range(2, n):\n    ans=gcd(ans, v[i]-v[i-1])\nprint((v[len(v)-1]-v[0])//ans+1-n) "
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
