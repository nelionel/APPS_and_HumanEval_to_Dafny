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
        _SRC = "n,m=map(int,input().split())\nA=[int(i)-1 for i in input().split()]\nds=[0]*m\nde=[[] for i in range(m)]\nh,dec=0,0\nfor i in range(n-1):\n  if A[i+1]-A[i]>0:\n    h+=A[i+1]-A[i]\n  else:\n    h+=A[i+1]+1\n    dec+=1\n  de[A[i+1]].append((i,(A[i+1]-A[i])%m))\nfor i in range(m):\n  for a in de[i]:\n    ds[(i-a[1]+1)%m]+=1\nans=float(\"inf\")\nfor i in range(m):\n  for a in de[i]:\n    h+=a[1]-1\n    dec-=1\n  h-=dec\n  ans=min(h,ans)\n  if i<=m-2:\n    dec+=ds[i+1]\n  \nprint(ans)"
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
