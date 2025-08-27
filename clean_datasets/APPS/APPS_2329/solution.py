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
        _SRC = "import  sys\ninput=sys.stdin.readline\nn,m=list(map(int,input().split()))\na=[int(x) for x in input().split()]\ns=[set() for i in range(m+1)]\n\nfor i in range(n):\n    s[a[i]].add(i+1)\n\nf=[0]*(m+2)\nfor i in range(m+1):\n    f[i]=i\n\ndef fin(x):\n    if f[x]==x:\n        return x\n    f[x]=fin(f[x])\n    return f[x]\nans=0\nfor i in range(1,m+1):\n    for j in s[i]:\n        if j in s[i] and j-1 in s[i]:\n            ans+=1\n\nout=[n-ans-1]\n\nfor i in range(m-1):\n    x,y=list(map(int,input().split()))\n    x=fin(x)\n    y=fin(y)\n\n    if len(s[x])<len(s[y]):\n        x,y=y,x\n    for i in s[y]:\n        if i in s[y] and i-1 in s[x]:\n            ans+=1\n        if i in s[y]  and i+1 in s[x]:\n            ans+=1\n\n    out.append(n-ans-1)\n    s[x]|=s[y]\n    f[y]=x\n\nprint('\\n'.join(str(x) for x in out))\n\n\n"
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
