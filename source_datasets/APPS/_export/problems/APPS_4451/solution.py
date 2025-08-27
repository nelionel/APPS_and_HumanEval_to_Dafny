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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn=int(input())\nA=list(map(int,input().split()))\n\nB=[(a,ind) for ind,a in enumerate(A)]\nB.sort()\n    \nDP=[0]*(n+1)\n\nfor i in range(3,n-2):\n    DP[i]=max(DP[i-1],DP[i-3]+B[i][0]-B[i-1][0])\n\n#print(DP)\n\nMAX=max(DP)\n\nx=DP.index(MAX)\n\nREMLIST=[]\n\nwhile x>0:\n    if DP[x]==DP[x-1]:\n        x-=1\n    else:\n        REMLIST.append(x)\n        x-=3\n\nREMLIST.sort()\nREMLIST.append(1<<60)\n\nprint(max(A)-min(A)-MAX,len(REMLIST))\n\nANS=[-1]*n\nremind=0\nNOW=1\n\nfor i in range(n):\n    if i==REMLIST[remind]:\n        NOW+=1\n        remind+=1\n    ANS[B[i][1]]=NOW\nprint(*ANS)\n\n\n"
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
