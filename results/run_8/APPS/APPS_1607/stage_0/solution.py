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
        _SRC = "n,k=list(map(int,input().split()))\nmod=998244353\n\nNEXT={(0,1):2,(1,2):2}#ww or wh,point k,\u5834\u5408\u306e\u6570\n\nfor i in range(1,n):\n    NOW=NEXT\n    NEXT=dict()\n    for key in NOW:\n        \n        \n\n        if key[0]==0:\n            if k-(n-i)*2<=key[1]<=k:\n                NEXT[key]=NEXT.get(key,0)+NOW[key]\n            if k-(n-i)*2<key[1]+1<=k:\n                NEXT[(0,key[1]+1)]=NEXT.get((0,key[1]+1),0)+NOW[key]\n                NEXT[(1,key[1]+1)]=NEXT.get((1,key[1]+1),0)+NOW[key]*2%mod\n\n\n        else:\n            if k-(n-i)*2<=key[1]<=k:\n                NEXT[key]=NEXT.get(key,0)+NOW[key]\n                NEXT[(0,key[1])]=NEXT.get((0,key[1]),0)+NOW[key]*2%mod\n\n            if k-(n-i)*2<key[1]+2<=k:\n                NEXT[(1,key[1]+2)]=NEXT.get((1,key[1]+2),0)+NOW[key]\n        #print(NOW,NEXT)\n\n\n\n\nANS=0\nfor key in NEXT:\n    if key[1]==k:\n        ANS=(ANS+NEXT[key])%mod\n\nprint(ANS)\n"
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
