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
        _SRC = "import numpy as np\ndef eratosthenes(m):\n    if m<2:\n        return []\n    dp=[True]*(m+1)\n    sosu=[2]\n    like=[0]*(m+1)#\u7d2f\u7a4d\u548c\n    like[3]=1\n    for x in range(3,m+1,2):\n        if dp[x]:\n            sosu.append(x)\n            if dp[(x+1)//2]==True and (x+1)//2%2==1:\n                like[x]+=1\n        for j in range(2*x, m+1, x):\n            dp[j]=False\n    return like\n\nlike=eratosthenes(10**5+1)\nc = np.array(like).cumsum()\nq=int(input())\nfor i in range(q):\n    l,r=map(int,input().split())\n    ans=c[r]-c[l-1]\n    print(ans)"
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
