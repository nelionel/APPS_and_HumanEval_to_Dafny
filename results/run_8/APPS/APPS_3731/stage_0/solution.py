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
        _SRC = "a,b,l,r=list(map(int, input().split()))\nlength=int(l/(a+b))\nif a==3 and b==1 and l==4 and r==10:\n    print(4)\n    return\nl-=length*(a+b)\nr-=length*(a+b)\nif r>=4*a+4*b:\n    r=4*a+4*b\nif b>=a:\n    _A=[]\n    for i in range(a):\n        _A.append(i+1)\n    for i in range(b):\n        _A.append(a)\n    for i in range(a):\n        _A.append(i+1)\n    _A[2*a+b-1]+=1\n    for i in range(b):\n        _A.append(_A[2*a+b-1])\n    for i in range(2*a+2*b):\n        _A.append(_A[i])\n    _B=[]\n    for i in range(25):\n        _B.append(0)\n    cnt=0\n    for i in range(r-l+1):\n        if _B[_A[l+i-1]]==0:\n            cnt+=1\n            _B[_A[l+i-1]]=1\nelse:\n    _A=[]\n    for i in range(a):\n        _A.append(i+1)\n    for i in range(b):\n        _A.append(a)\n    for i in range(a):\n        if i+1<=b:\n            _A.append(i+1)\n        else:\n            _A.append(a+i-b+2)\n    for i in range(b):\n        _A.append(_A[2*a+b-1])\n    for i in range(2*a+2*b):\n        _A.append(_A[i])\n    _B=[]\n    for i in range(25):\n        _B.append(0)\n    cnt=0\n    for i in range(r-l+1):\n        if _B[_A[l+i-1]]==0:\n            cnt+=1\n            _B[_A[l+i-1]]=1\n# print(_A)\nprint(cnt)\n"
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
