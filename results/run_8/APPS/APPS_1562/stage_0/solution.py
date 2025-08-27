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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,m,k,q=list(map(int,input().split()))\nTR=[list(map(int,input().split())) for i in range(k)]\nSAFE=list(map(int,input().split()))\nSAFE.sort()\n\nTRLIST=[[] for i in range(n+1)]\n\nfor x,y in TR:\n    TRLIST[x].append(y)\n\nwhile TRLIST[-1]==[]:\n    TRLIST.pop()\n    n-=1\n\n\nSTART={1:0} #place,step\n\nimport bisect\n\nfor step in range(1,n):\n    if TRLIST[step]==[] and step!=1:\n        continue\n    elif TRLIST[step]==[] and step==1:\n        MIN=MAX=1\n    else:\n        MIN=min(TRLIST[step])\n        MAX=max(TRLIST[step])\n\n    MINind=max(0,bisect.bisect_left(SAFE,MIN)-1)\n    MIN_L=SAFE[MINind]\n    if MINind==q-1:\n        MIN_R=MIN_L\n    else:\n        MIN_R=SAFE[MINind+1]\n\n    MAXind=max(0,bisect.bisect_left(SAFE,MAX)-1)\n    MAX_L=SAFE[MAXind]\n    if MAXind==q-1:\n        MAX_R=MAX_L\n    else:\n        MAX_R=SAFE[MAXind+1]\n    \n\n    NEXT=dict()\n\n    for start in START:\n        st=START[start]\n        \n        NEXT[MIN_L]=min(st+abs(MAX-start)+abs(MAX-MIN)+abs(MIN_L-MIN),NEXT.get(MIN_L,1<<50))\n        NEXT[MIN_R]=min(st+abs(MAX-start)+abs(MAX-MIN)+abs(MIN_R-MIN),NEXT.get(MIN_R,1<<50))\n        NEXT[MAX_L]=min(st+abs(MIN-start)+abs(MAX-MIN)+abs(MAX_L-MAX),NEXT.get(MAX_L,1<<50))\n        NEXT[MAX_R]=min(st+abs(MIN-start)+abs(MAX-MIN)+abs(MAX_R-MAX),NEXT.get(MAX_R,1<<50))\n\n    START=NEXT\n    #print(START)\n\nLAST=1<<50\n\nif TRLIST[n]==[]:\n    print(min(START.values())+n-1)\n    return\n\nMIN=min(TRLIST[n])\nMAX=max(TRLIST[n])\n#print(START)\nfor start in START:\n    st=START[start]\n    \n    LAST=min(LAST,st+abs(MAX-start)+abs(MAX-MIN),st+abs(MIN-start)+abs(MAX-MIN))\n\n\nprint(LAST+n-1)\n\n    \n    \n"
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
