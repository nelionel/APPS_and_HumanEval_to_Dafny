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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\nnum=[0]*100001\nfor i in a:\n  num[i]+=1\nx=0\nfor i in num:\n  if i<=0:\n    continue\n  elif i%2==0:\n    n-=i\n    x+=1\n  else:\n    n-=i-1\n    \nif x%2:\n  x-=1\n  \nprint(n+x)"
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
