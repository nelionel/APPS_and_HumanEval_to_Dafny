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
        _SRC = "a,b=list(map(int,input().split()))\nc,d=list(map(int,input().split()))\ne=a*b\nf=c*d\nn=0\nwhile e%2==0:e=e//2\nwhile e%3==0:e=e//3\nwhile f%2==0:f=f//2\nwhile f%3==0:f=f//3\nif e!=f:print(\"-1\")\nelse:\n   i=0\n   j=0\n   e=a*b\n   f=c*d\n   while e%3==0:\n      e=e//3\n      i+=1\n   while f%3==0:\n      f=f//3\n      j+=1\n   k=i-j\n   if k>0:\n      for i in range(k):\n         n+=1\n         if a%3==0:a=a*2//3\n         else:b=b*2//3\n   else:\n      for i in range(0-k):\n         n+=1\n         if c%3==0:c=c*2//3\n         else:d=d*2//3\n   e=a*b\n   f=c*d\n   i=0\n   j=0\n   while e%2==0:\n      e=e//2\n      i+=1\n   while f%2==0:\n      f=f//2\n      j+=1\n   k=i-j\n   if k>0:\n      for i in range(k):\n         n+=1\n         if a%2==0:a=a//2\n         else:b=b//2\n   else:\n      for i in range(0-k):\n         n+=1\n         if c%2==0:c=c//2\n         else:d=d//2\n   print(n)\n   print(a,b)\n   print(c,d)\n"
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
