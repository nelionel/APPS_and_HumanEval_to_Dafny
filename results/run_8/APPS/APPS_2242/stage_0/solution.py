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
        _SRC = "s=input()[::-1]\nalist=[0]*2019\nnum1=0\nnum2=1/10\nlens=len(s)\nfor i in range(lens):\n  num2=int(((num2)*10)%2019)\n  num1=(num1+int(s[i])*(num2))%2019\n  alist[num1]+=1\nalist[0]+=1\nans=0\nfor i in range(2019):\n  ans+=alist[i]*(alist[i]-1)//2\nprint(ans)"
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
