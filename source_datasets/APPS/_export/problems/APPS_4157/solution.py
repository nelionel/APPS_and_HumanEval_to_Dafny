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
        _SRC = "def powof3(x):\n    ans=0\n    while(x%3==0):\n        x=x//3\n        ans+=1\n    return ans\n\n\nn=int(input())\na=list(map(int,input().split()))\nfor i in range(n):\n    a[i]=[-1*powof3(a[i]),a[i]]\na.sort()\nfor i in range(n):\n    a[i]=a[i][1]\nprint(*a)"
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
