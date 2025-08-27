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
        _SRC = "from collections import *\nc=Counter()\nans=n=int(input())\ns=input()\nk=len(set(s))\ni=j=t=0\nwhile j<n:\n    while len(c)<k and j<n: c[s[j]]+=1; j+=1\n    while len(c)==k:\n        if j-i<ans: ans=j-i\n        c[s[i]]-=1\n        if c[s[i]]==0: del c[s[i]]\n        i+=1\n    \nprint(ans)"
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
