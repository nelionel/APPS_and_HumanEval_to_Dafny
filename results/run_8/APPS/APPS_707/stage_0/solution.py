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
        _SRC = "import sys\ninput=sys.stdin.readline\n\ndef gcd(x,y):\n    if y==0:\n        return x\n    if x<y:\n        x,y=y,x\n    return gcd(y,x%y)\n\nn,m=map(int,input().split())\nX=list(map(int,input().split()))\nP=list(map(int,input().split()))\nd=X[1]-X[0]\nfor i in range(2,n):\n    d=gcd(d,X[i]-X[i-1])\nfor i,p in enumerate(P):\n    if d%p==0:\n        print('YES')\n        print(X[0],i+1)\n        break\nelse:\n    print('NO')"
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
