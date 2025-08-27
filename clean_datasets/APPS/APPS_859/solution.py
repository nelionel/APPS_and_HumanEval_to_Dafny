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
        _SRC = "s=input()\nt=input()\na=0\nb=0\nc=0\nfor i in range(len(s)):\n   if s[i]=='+':a+=1\n   else:a-=1\nfor i in range(len(t)):\n   if t[i]=='+':b+=1\n   elif t[i]=='-':b-=1\n   else:c+=1\nx=a-b\nd=0-c\ny=0-1\nfor i in range(c+1):\n   if d==x:y=i\n   d+=2\n\ndef fact(n):\n   w=1\n   for i in range(n):\n      w*=(i+1)\n   return(w)\n  \ndef parmi(k,n):\n   w=1\n   w*=fact(n)\n   w//=fact(k)\n   w//=fact(n-k)\n   return(w)\n   \ndef puiss(k,n):\n   w=1\n   for i in range(n):\n      w*=k\n   return(w)\n   \nif y==-1:print(0.0)\nelse:print(parmi(y,c)/puiss(2,c))\n"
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
