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
        _SRC = "n=int(input())\nl1=list(map(int,input().split()))\nl2=list(map(int,input().split()))\nfined=0\ni=0\nj=0\nd1={}\nwhile i<n and j<n:\n    if l1[i] in d1:\n        i+=1\n        continue\n    if l1[i]==l2[j]:\n        i+=1\n        j+=1\n    else :\n        while j<n and l2[j]!=l1[i]:\n            d1[l2[j]]=1\n            j+=1\n            fined+=1\nprint(fined)"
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
