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
        _SRC = "def g():\n return list(map(int,input().split()))\nn,m,k=g()\np=list(range(n+1))\nz=[0]*(n+1)\nfor x in g():\n z[x]=1\ne=[]\nfor i in range(m):\n u,v,w=g()\n e+=[(w,u,v)]\ne=sorted(e)\ndef q(x):\n if x!=p[x]:\n  p[x]=q(p[x])\n return p[x]\nfor w,u,v in e:\n u=q(u);v=q(v)\n if u!=v:\n  if u%5==3:\n   u,v=v,u\n  p[u]=v;z[v]+=z[u]\n  if z[v]==k:\n   print(((str(w)+' ')*k));return\n"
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
