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
        _SRC = "def gcd(a,b):\n    if b == 0:\n        return a\n    return gcd(b,a%b)\ndef lcm(a,b):\n    return (a*b)//gcd(a,b)\nt,w,b = map(int,input().split())\nlc = lcm(w,b)\nmn = 0\nif w > b:\n    mn = b\nelse:\n    mn = w\nans = mn*(t//lc+1)-1\nval = (t//lc)*lc + mn - 1\nif t - val < 0:\n    ans += t-val\ng = gcd(ans,t)\nans //= g\nt //= g\nprint(ans,end=\"\")\nprint(\"/\",end=\"\")\nprint(t)"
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
