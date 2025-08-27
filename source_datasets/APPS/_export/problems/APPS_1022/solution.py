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
        _SRC = "n=int(input())\n#x,y,z,t1,t2,t3=map(int,input().split())\na=list(map(int,input().split()))\nb=list(map(int,input().split()))\n\ns=[0]*n\n\nans=True\n\nfor i in range(n):\n    ans=ans and a[i]<=i and b[i]<=(n-i-1)\n    s[i]=n-a[i]-b[i]\n\ndef qwe(s,j):\n    l,r=0,0\n    for i in range(len(s)):\n        if i<j and s[i]>s[j]: l+=1\n        elif i>j and s[i]>s[j]: r+=1\n    return l,r\n\n\n\nif ans:\n    for i in range(n):\n        l,r=qwe(s,i)\n        ans=ans and a[i]==l and b[i]==r\n        \n    \n\n    \nif ans:\n    print('YES')\n    for i in range(n):\n        print(n-a[i]-b[i],end=' ')\nelse: print('NO')\n\n\n\n"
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
