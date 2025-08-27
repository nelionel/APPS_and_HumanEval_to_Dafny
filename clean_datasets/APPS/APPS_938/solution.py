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
        _SRC = "a,b = map(int, input().split())\nn = int((1+(1+8*(a+b))**0.5)/2-1)\ncon = [x for x in range(1, n+1)]\ncon=con[::-1]\ncon1=[]\ncon2=[]\na1=a\nb1=b\na=max(a,b)\nb=min(a1,b1)\n\n\n\nfor i in range(0,len(con)):\n    if a-con[i]>0:\n        con1.append(con[i])\n        a-=con[i]\n        con[i]=0\n    elif a-con[i]==0:\n        con1.append(con[i])\n        con[i]=0\n        break\n        \ncon2=[]        \n     \nfor i in con:\n    if i!=0:\n        con2.append(i)\n\na2=len(con1) \nb2=len(con2)    \nhuy=con1[::-1]\nhuy1=con2[::-1]    \nif a1<=b1:\n    print(b2)\n    print(*huy1)\n\n    print(a2)\n    print(*huy)\nelse:\n    print(a2)\n    print(*huy)    \n    print(b2)\n    print(*huy1)    "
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
