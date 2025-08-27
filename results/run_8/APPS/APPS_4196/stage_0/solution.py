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
        _SRC = "import sys\ninput = sys.stdin.readline # for speed up\n#sys.setrecursionlimit(10**9)\n\nn=int(input())\na=list(map(int,input().split()))\n\nl=[0]*(n+2)\nr=[0]*(n+2)\nl[1]=a[0]\nr[n]=a[n-1]\nimport math \nfor ii in range(1,n):\n  l[ii+1]=math.gcd(l[ii],a[ii])\n  r[n-ii]=math.gcd(r[n-ii+1],a[n-1-ii])\n#print(r)\n#print(l)\nans=0\nfor ii in range(1,n+1):\n  ans=max(ans,math.gcd(l[ii-1],r[ii+1]))\n  #print(l[ii-1],r[ii+1])\nprint(ans)\n"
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
