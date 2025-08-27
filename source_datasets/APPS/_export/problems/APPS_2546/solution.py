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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt=int(input())\n\nfor test in range(t):\n\n    n,s=list(map(int,input().split()))\n    LR=[tuple(map(int,input().split())) for i in range(n)]\n    LR.sort(reverse=True)\n\n    R=[r for l,r in LR]\n    R.sort()\n\n    #print(LR,R)\n\n    MIN=LR[n//2][0]\n    MAX=R[n//2]\n    \n    OK=(n+1)//2\n\n    while MIN!=MAX:\n        mid=(MIN+MAX+1)//2\n        #print(MIN,MAX,mid)\n        count=0\n        money=0\n\n        for l,r in LR:\n\n            if count<OK:\n                if r>=mid:\n                    money+=max(l,mid)\n                    count+=1\n                else:\n                    money+=l\n\n            else:\n                money+=l\n\n        if count>=OK and money<=s:\n            MIN=mid\n        else:\n            MAX=mid-1\n\n    print(MIN)\n                \n            \n\n        \n\n        \n"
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
