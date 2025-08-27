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
        _SRC = "n,w56=map(int,input().split())\nif(n==1):\n    x=[int(input())]\nelse:\n    x=[int(i) for i in input().split()]\nk,w90=map(int,input().split())\nif(k==1):\n    y=[int(input())]\nelse:\n    y=[int(i) for i in input().split()]\nt=0\nimport collections\nfor i in range(1,35):\n    m=collections.Counter()\n    for j in range(n):\n        m[((x[j]-(2**(i-1)))%(2**i))]+=1\n    for j in range(k):\n        m[(y[j])%(2**i)]+=1\n    t=max(t,max([m[o] for o in m.keys()]))\nif(t>=2):\n    print(t)\nelse:\n    p=0\n    for i in range(len(x)):\n        for j in range(len(y)):\n            if(x[i]==y[j]):\n                print(2)\n                p=1\n                break\n        if(p==1):\n            break\n    if(p==0):\n        print(1)"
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
