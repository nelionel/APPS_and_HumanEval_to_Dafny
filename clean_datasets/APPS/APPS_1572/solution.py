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
        _SRC = "n=int(input())\n\nL=list(map(int,input().split()))\n\nif(n==1 or n==2):\n    print(n)\nelse:\n    length=2\n    i=2\n    maxx=2\n    while(i<n):\n        if(L[i]==L[i-1]+L[i-2]):\n            length+=1\n        else:\n            if(length>maxx):\n                maxx=length\n            length=2\n        i+=1\n    if(length>maxx):\n        maxx=length\n    print(maxx)\n"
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
