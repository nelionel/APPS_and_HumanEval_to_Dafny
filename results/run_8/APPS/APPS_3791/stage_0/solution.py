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
        _SRC = "def main():\n    n=int(input())\n    A=list(map(int,input().strip().split(' ')))\n\n    def brutal(A):\n        n=len(A)\n        for i in range(n):\n            temp=0\n            pos=0\n            neg=0\n            for j in range(n):\n                temp+=abs(A[j]-(j+i)%n)\n                if A[j]-(j+i)%n>0:\n                    pos+=1\n                else:\n                    neg+=1\n\n            print(temp,i,pos,neg,'ans,shift,+ve,-ve')    \n\n\n    for i in range(len(A)):\n        A[i]-=1\n\n    ans=0\n    pos=0\n    neg=0\n    change=[0 for i in range(len(A))]\n\n    for i in range(len(A)):\n        ans+=abs(A[i]-i)\n        if A[i]-i>0:\n            pos+=1\n        else:\n            neg+=1\n        if A[i]-i>0:\n            change[i]=A[i]-i\n        elif A[i]==i:\n            change[i]=0\n        else:\n            if A[i]!=0:\n                change[i]=A[i]+n-i\n            else:\n                change[i]=0\n    MIN=ans\n    index=0\n    #print(ans)\n    collect=[[] for i in range(n)]\n    for x in range(len(change)):\n        collect[change[x]]+=[x]\n    #print(collect)\n\n    #print(ans,pos,neg)    \n    for s in range(1,n):  \n        ans-=abs(A[n-s]-n+1)\n        ans+=abs(A[n-s]-0)\n        neg-=1\n\n        ans-=pos\n        ans+=neg\n        if A[n-s]>0:\n            pos+=1\n        else:\n            neg+=1\n\n\n        pos-=len(collect[s])\n        neg+=len(collect[s])\n        #print(ans,pos,neg)\n        if ans<MIN:\n            MIN=ans\n            index=s\n    print(MIN,index)        \n    #brutal(A)        \nmain() "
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
