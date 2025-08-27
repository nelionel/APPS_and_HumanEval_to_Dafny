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
        _SRC = "N,M=map(int,input().split())\na=list(map(int,input().split()))\nb=list(map(int,input().split()))\ncd=[list(map(int,input().split())) for i in range(M)]\nli=[[] for i in range(N+1)]\nfor i in range(M):\n    li[cd[i][0]].append(cd[i][1])\n    li[cd[i][1]].append(cd[i][0])\nli2=[0]*(N+1)\nnum=0\nfor i in range(1,N+1):\n    deque=[i]\n    if li2[i]!=0:\n        break\n    li2[i]=i\n    num=i\n    while deque:\n        x=deque.pop(0)\n        for j in li[x]:\n            if li2[j]==0:\n                li2[j]=i\n                deque.append(j)\nli3=[[] for i in range(num)]\nfor i in range(1,N+1):\n    li3[li2[i]-1].append(i-1)\nfor i in range(len(li3)):\n    A=0\n    B=0\n    for j in range(len(li3[i])):\n        A+=a[li3[i][j]]\n        B+=b[li3[i][j]]\n    if A!=B:\n        print(\"No\")\n        break\n    elif i==len(li3)-1:\n        print(\"Yes\")"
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
