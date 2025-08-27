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
        _SRC = "n=int(input())\nC=[0]+list(map(int,input().split()))\n\n#n=5000\n#C=list(range(n+1))\n\nA=[]\nfor i in range(1,n+1):\n    if C[i]!=C[i-1]:\n        A.append(C[i])\n\nL=len(A)\nDP=[[[0]*L for i in range(L)] for j in range(2)]\n#\u5de6\u306e\u8272\u306b\u63c3\u3048\u308b or \u53f3\u306e\u8272\u306b\u63c3\u3048\u308b,\u5de6\u304b\u3089i\uff5ej\u756a\u76ee\u3092\n\ndef color(r,i,j):#i<j\n    if r==1:\n        if A[i]==A[j]:\n            DP[r][i][j]=min(DP[0][i][j-1],DP[1][i][j-1]+1)\n        else:\n            DP[r][i][j]=min(DP[0][i][j-1]+1,DP[1][i][j-1]+1)\n\n    else:\n        if A[i]==A[j]:\n            DP[r][i][j]=min(DP[1][i+1][j],DP[0][i+1][j]+1)\n        else:\n            DP[r][i][j]=min(DP[1][i+1][j]+1,DP[0][i+1][j]+1)\n\nfor i in range(1,L):\n    for j in range(L-i):\n        color(0,j,i+j)\n        color(1,j,i+j)\n\n    #print(DP)\n\nprint(min(DP[0][0][L-1],DP[1][0][L-1]))\n"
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
