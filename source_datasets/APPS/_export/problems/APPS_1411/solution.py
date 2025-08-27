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
        _SRC = "\ndef bins(sortedlist,x):\n    n=len(sortedlist)\n    start = 0\n    end = n - 1\n\n    while(start <= end):\n        mid =int( (start + end)/2)\n        if (x == sortedlist[mid][0]):\n            return mid\n        elif(x < sortedlist[mid][0]):\n            end = mid - 1\n        else:\n            start = mid + 1 \n \n    if(sortedlist[mid][0]<=x):\n        return mid\n    else:\n        return mid-1\n\n\n\n\nn,s=list(map(int,input().split()))\nhap=[]\n\nfor i in range(n):\n    hap.append(list(map(int,input().split())))\na=0\nmax1=0\nb=0\nsla=[]\nslb=[]\nslab=[]\nfor i in range(n):\n    temp=hap[i][0]\n    hap[i][0]=hap[i][1]\n    hap[i][1]=hap[i][2]\n    hap[i][2]=temp\nfor i in range(n):\n\n    slab.append([hap[i][0]-hap[i][1],hap[i][2]])\nhappi=0\nfor i in range(n):\n    if(hap[i][0]>hap[i][1]):\n        a+=hap[i][2]\n        happi+=hap[i][2]*hap[i][0]\n    else:\n        b+=hap[i][2]\n        happi+=hap[i][2]*hap[i][1]\nsla.sort()\nslb.sort()\nslab.sort()\nif((a%s +  b%s)>s):\n    print(happi)\nelse:\n    loc=bins(slab,0)\n    happia=happi\n    count=0\n    #print(a,b)\n    b=b%s\n    a=a%s\n    left=b%s\n    \n    while(left>0):\n        if(slab[loc+count][1]<left):\n            happia+=slab[loc+count][0]*slab[loc+count][1]\n            left-=slab[loc+count][1]\n        else:\n            happia+=slab[loc+count][0]*left\n            break\n        count-=1\n    left=a%s\n    count=0\n    happib=happi\n    \n    while(loc<n and slab[loc][0]<=0):\n        loc+=1\n    #print(slab[loc][0])\n    while(left>0):\n        if(slab[loc+count][1]<left):\n            happib-=slab[loc+count][0]*slab[loc+count][1]\n            left-=slab[loc+count][1]\n        else:\n            happib-=slab[loc+count][0]*left\n            break\n        count+=1\n    #print(happia,happib,happi)\n    print(max(happia,happib))  \n"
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
