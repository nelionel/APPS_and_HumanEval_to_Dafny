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
        _SRC = "from math import inf\nn=int(input())\n\na = input()\na= [int(i) for i in a.split()]\ns  =input()\ns  = [int(i) for i in s.split()]\nans  =  inf\nfor j in range(1 , n-1):\n    ll , lr = inf , inf\n    for q in range(j+1,n):\n        if a[j]<a[q]:\n            lr = min(lr , s[q])\n    for q in range(j):\n        if a[j]>a[q]:\n            ll = min(ll , s[q]) \n    ans= min(ans , ll+lr+s[j])\nif ans==inf:\n    print(-1)\nelse:\n    print(ans)\n"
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
