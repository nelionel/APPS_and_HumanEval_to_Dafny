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
        _SRC = "a=input().split()\nn=int(a[0])\nm=int(a[1])\n\np = []\nrnk = []\n\ndef init(s):\n    nonlocal p\n    nonlocal rnk\n    for i in range(0,s):\n        p.append(i)\n    rnk = [1]*s\n\ndef fs(v):\n    nonlocal p\n    if p[v]==v:\n        return v\n    ans = fs(p[v])\n    p[v]=ans\n    return ans\n\ndef us(a,b):\n    nonlocal p\n    nonlocal rnk\n    a=fs(a)\n    b=fs(b)\n    if a==b:\n        rnk[a]+=1\n        return\n    if rnk[a]>rnk[b]:\n        p[b]=a\n        rnk[a]+=rnk[b]\n    else:\n        p[a]=b\n        rnk[b]+=rnk[a]\n\ninit(n)\n\nfor i in range(0,m):\n    e=input().split()\n    us(int(e[0])-1,int(e[1])-1)\nD = {}\nfor i in range(0,n):\n    if D.get(fs(i))==None:\n        D[fs(i)]=1\n    else:\n        D[fs(i)]+=1\n\nans=0\n\nfor i in D:\n    if rnk[i]==D[i]:\n        ans+=1\nprint(ans)\n\n"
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
