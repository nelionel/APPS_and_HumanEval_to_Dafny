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
        _SRC = "l=input().strip().split(\" \");\nn=int(l[0]);\nm=int(l[1]);\nt=m;\nv=[];\nfor i in range(n+1):\n  v.append([]);\nwhile t>0:\n  l=input().strip().split(\" \");\n  a=int(l[0]);\n  b=int(l[1]);\n  v[a].append(b);\n  t-=1;\n\nans=0 ;\nfor p in range(1,n+1):\n  gp={};\n  for ch in range(1,n+1):\n    gp[ch]=0;\n  \n  for u in v[p]:\n    for x in v[u]:\n      if(x!=p):\n        gp[x]+=1;\n  #print(gp);\n   \n  for ch in gp:\n    ans+=(gp[ch]*(gp[ch]-1))//2;\n  \nprint (ans);\n"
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
