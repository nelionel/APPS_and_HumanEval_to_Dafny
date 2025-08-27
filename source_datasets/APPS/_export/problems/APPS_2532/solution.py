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
        _SRC = "p,q=list(map(int,input().split()))\nif(p!=0):\n a=list(map(int,input().split()))\nif(q!=0):\n b=list(map(int,input().split()))\n d=list(map(int,input().split()))\ns=list(map(int,input().split()))\nfor i in range(10):\n c=0\n for j in range(1,p+1):\n  c+=s[len(s)-j]*a[j-1]\n for k in range(0,q):\n  c+=b[k]*d[k]**(i+10)\n s.append(c%10**6)\ns=list([str(x) for x in s])\nprint(' '.join(s[10:21]))\n"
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
