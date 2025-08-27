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
        _SRC = "n,m,a=map(int,input().split())\nb=list(map(int,input().split()))\nfor i in range(m):\n    if i==0:\n        diffs=[b[0]]\n    else:\n        diffs.append(b[i]-b[i-1])\npowers=[a%998244353]\nfor i in range(30):\n    powers.append(powers[-1]**2%998244353)\ndef power(x,y,binpowers):\n    prod=1\n    bits=bin(y)[2:]\n    bits=bits[::-1]\n    for i in range(len(bits)):\n        if bits[i]==\"1\":\n            prod*=binpowers[i]\n            prod%=998244353\n    return prod\nmaxi=b[-1]\nprod1=power(a,n-2*maxi,powers)\nfor guy in diffs:\n    newprod=power(a,guy,powers)\n    newprod=(newprod*(newprod+1))//2\n    newprod%=998244353\n    prod1*=newprod\n    prod1%=998244353\nprint(prod1)"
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
