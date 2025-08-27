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
        _SRC = "import sys\n#sys.stdin=open(\"data.txt\")\ninput=sys.stdin.readline\n\nn,a,b=map(int,input().split())\n\nif a<b: a,b=b,a\n\nif b==0:\n    # 1 01 001 0001 ... is optimal, plus a long series of 0's\n    print((n-1)*a)\nelse:\n    # pascal's triangle thing\n    pascal=[[1]*20005]\n    for i in range(20004):\n        newrow=[1]\n        for j in range(1,20005):\n            newrow.append(newrow[-1]+pascal[-1][j])\n            if newrow[-1]>n: break\n        pascal.append(newrow)\n    def getcom(a,b):\n        # return a+b choose b\n        # if larger than n, return infinite\n        if len(pascal[a])>b: return pascal[a][b]\n        if b==0: return 1\n        if b==1: return a\n        return 100000005\n\n    # start with the null node (prefix cost 0)\n    # can split a node into two other nodes with added cost c+a+b\n    # new nodes have prefix costs c+a, c+b\n    # want n-1 splits in total\n    n-=1    # now represents number of splits needed\n\n    # binary search the last cost added\n    lo=0\n    hi=a*int((n**0.5)*2+5)\n\n    while 1:\n        mid=(lo+hi)//2\n        # count stuff\n        c0=0    # < mid\n        c1=0    # = mid\n        for i in range(mid//a+1):\n            j=(mid-i*a)//b\n            if (mid-i*a)%b!=0:\n                # c0 += iC0 + (i+1)C1 + (i+2)C2 + ... + (i+j)Cj\n                for k in range(j+1):\n                    #print(mid,i,k)\n                    c0+=getcom(i,k)\n                    if c0>n: break\n            else:\n                for k in range(j):\n                    #print(mid,i,k)\n                    c0+=getcom(i,k)\n                    if c0>n: break\n                #print(mid,i,j,\"c1\")\n                c1+=getcom(i,j)\n        #print(mid,\"is\",c0,c1)\n        if n<c0:\n            hi=mid-1\n        elif c0+c1<n:\n            lo=mid+1\n        else:\n            # mid is correct cutoff\n            lowcost=0   # sum of all cost, where cost < mid\n            for i in range(mid//a+1):\n                j=(mid-i*a)//b\n                if (mid-i*a)%b!=0:\n                    for k in range(j+1):\n                        lowcost+=getcom(i,k)*(i*a+k*b)\n                else:\n                    for k in range(j):\n                        lowcost+=getcom(i,k)*(i*a+k*b)\n            temp=lowcost+(n-c0)*mid\n            print(temp+n*(a+b))\n            break"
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
