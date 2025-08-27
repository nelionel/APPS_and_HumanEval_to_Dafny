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
        _SRC = "def main():\n    n=int(input())\n    a=list(map(int,input().split()))\n    a.sort(reverse=True)\n    mod=sum(a)%2\n    counts=[0]*(n+1)\n    for guy in a:\n        counts[guy]+=1\n    cumcounts=[counts[0]]\n    for i in range(n):\n        cumcounts.append(cumcounts[-1]+counts[i+1])\n    partialsums=[0]\n    curr=0\n    for i in range(n):\n        curr+=(i+1)*counts[i+1]\n        partialsums.append(curr)\n    partialsums.append(0)\n    cumcounts.append(0)\n    sumi=0\n    diffs=[]\n    altdiffs=[]\n    for i in range(n):\n        sumi+=a[i]\n        rhs=i*(i+1)\n        if a[i]>i:\n            rhs+=partialsums[i]+(i+1)*(n-i-1-cumcounts[i])\n        else:\n            rhs+=partialsums[a[i]-1]+a[i]*(n-i-1-cumcounts[a[i]-1])\n        diffs.append(sumi-rhs)\n        \n        rhs2=(i+1)*(i+2)\n        if a[i]>i+1:\n            rhs2+=partialsums[i+1]+(i+2)*(n-i-1-cumcounts[i+1])\n        else:\n            rhs2+=partialsums[a[i]-1]+a[i]*(n-i-1-cumcounts[a[i]-1])\n        altdiffs.append(sumi-rhs2)\n    mini=max(diffs)\n    maxi=-max(altdiffs)\n    mini=max(mini,0)\n    maxi=min(maxi,n)\n    out=\"\"\n    if mini%2!=mod:\n        mini+=1\n    if maxi%2==mod:\n        maxi+=1\n    for guy in range(mini,maxi,2):\n        out+=str(guy)+\" \"\n    if mini>maxi:\n        print(-1)\n    else:\n        print(out)\nmain()"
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
