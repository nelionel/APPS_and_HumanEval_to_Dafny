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
        _SRC = "import bisect\nn,m=list(map(int,input().split()))\nL1=list(map(int,input().split()))\nL2=list(map(int,input().split()))\nx=int(input())\nnewL1=[0]\nnewL2=[0]\nfor i in L1:newL1.append(newL1[-1]+i)\nfor i in L2:newL2.append(newL2[-1]+i)\nmin1=[]\nmin2=[]\nmx=9999999999999999999\nfor i in range(1,n+1):\n    m1=mx\n    for j in range(n-i+1):\n        if newL1[j+i]-newL1[j]<m1:m1=newL1[j+i]-newL1[j]\n    min1.append(m1)\nfor i in range(1,m+1):\n    m2=mx\n    for j in range(m-i+1):\n        if newL2[j+i]-newL2[j]<m2:m2=newL2[j+i]-newL2[j]\n    min2.append(m2)\narea=0\nfor i in range(n):\n    k=x//min1[i]\n    for j in range(m):\n        if min2[j]>k:break\n    if min2[-1]<=k:j+=1\n    if area<j*(i+1):area=j*(i+1)\nprint(area)\n"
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
