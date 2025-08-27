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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt=int(input())\nfor tests in range(t):\n    S=input().strip()\n    m=int(input())\n    B=list(map(int,input().split()))\n\n    LIST=[0]*26\n\n    for s in S:\n        LIST[ord(s)-97]+=1\n\n    ANS=[0]*m\n    ind=25\n\n    while max(B)>=0:\n        L=[]\n        for i in range(m):\n            if B[i]==0:\n                L.append(i)\n                B[i]=-1\n\n        LEN=len(L)\n\n        while LIST[ind]<LEN:\n            ind-=1\n\n        for l in L:\n            ANS[l]=ind\n\n        ind-=1\n\n        for l in L:\n            for i in range(m):\n                B[i]-=abs(i-l)\n\n    #print(ANS)\n    print(\"\".join([chr(a+97) for a in ANS]))\n                \n        \n\n    \n\n    \n    \n"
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
