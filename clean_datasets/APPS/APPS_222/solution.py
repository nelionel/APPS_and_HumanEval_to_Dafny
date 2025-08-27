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
        _SRC = "ar=[]\nfor i in range(1,10**5):\n    if(i*i>2*10**9):break\n    ar.append(i*i)\ns=input()\nans=len(s)\nfor x in ar:\n    s2=str(x)\n    i=0\n    for x in range(len(s)):\n        if i<len(s2) and s[x]==s2[i]:\n            i+=1\n    if(i==len(s2)):\n        ans=min(ans,len(s)-i)\nif(ans==len(s)):\n    print(-1)\nelse:\n    print(ans)"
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
