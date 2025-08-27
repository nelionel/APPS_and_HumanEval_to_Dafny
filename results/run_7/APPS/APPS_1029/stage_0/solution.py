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
        _SRC = "s=input().strip()\nn=len(s)\ni=0\nk=1\nj=0\nwhile i<n:\n    #print(i,j)\n    j=i\n    i+=1\n    while i<n and s[i]=='0':\n        i+=1\n    if j>i-j:\n        k+=1\n    elif j==i-j:\n        if s[:j]>=s[j:i]:\n            k+=1\n        else:\n            k=1\n    else:\n        k=1\nprint(k)"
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
