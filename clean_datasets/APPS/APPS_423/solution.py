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
        _SRC = "p=1048583\nq=1048589\nmodd=p*q*p*q\nn,k=tuple(map(int,input().split()))\na=[0]\nwenhao=0\ngai=0\nfor i in range(n+1):\n    m=input()\n    if m[0]=='?':\n        a.append('?')\n        wenhao+=1\n    else:\n        a.append(int(m))\n        gai+=1\n\nif k==0:\n    if (a[1]=='?' and gai&1==1) or a[1]==0:\n        print('Yes')\n    else:\n        print('No')\nelse:\n    if wenhao!=0:\n        if n&1==1:\n            print('Yes')\n        else:\n            print('No')\n    else:\n        m=a[n+1]\n        nn=a[n]\n        for i in range(n,0,-1):\n            m,nn=(nn+k*m)%modd,a[i-1]\n        if m==0:\n            print('Yes')\n        else:\n            print('No')\n"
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
