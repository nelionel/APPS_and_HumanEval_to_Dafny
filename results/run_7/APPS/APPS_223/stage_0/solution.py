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
        _SRC = "p=10**9+7\nimport math\ndef inv(k,p):\n    prod=1\n    while k>1:\n        prod*=(p//k+1)\n        k=(k*(p//k+1))%p\n    return prod%p\nn=int(input())\na=[]\nk=int(math.log2(n))\nx=n\nwhile x>0:\n    y=x//2\n    a.append(x-y)\n    x=y\nc=[sum(a[i:]) for i in range(k+1)]\nb=[n//(3*2**i)-n//(6*2**i) for i in range(k+1)]\nd=[n//2**i-n//(3*2**i) for i in range(k+1)]\nfacs=[1]*(n+1)\nfor i in range(2,n+1):\n    facs[i]=(i*facs[i-1])%p\nif n<3*(2**(k-1)):\n    start=k\nelse:\n    start=0\ntot=0\nfor j in range(start,k+1):\n    prod=1\n    for i in range(j,k):\n        prod*=b[i]\n    prod*=d[j]\n    for i in range(j):\n        prod*=a[i]\n    prod%=p\n    prod*=facs[n]\n    e=[a[i] for i in range(j)]+[d[j]]+[b[i] for i in range(j,k)]\n    f=[sum(e[:i+1]) for i in range(k+1)]\n    g=1\n    for guy in f:\n        g*=guy\n    prod*=inv(g,p)\n    prod%=p\n    tot+=prod\nprint(tot%p)"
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
