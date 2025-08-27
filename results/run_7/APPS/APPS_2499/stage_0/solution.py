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
        _SRC = "import sys\ninput = sys.stdin.readline\n \nN=int(input())\nA=list(map(int,input().split()))\n \nXOR=0\nfor a in A:\n    XOR^=a\n \nfor i in range(N):\n    A[i] &=~XOR\n    \nUSED=[0]*N\n \nfor bi in range(60,-1,-1):\n    for i in range(N):\n        if USED[i]==0 and A[i] & (1<<bi)!=0:\n            USED[i]=1\n            useind=i\n            break\n    else:\n        continue\n \n    for i in range(N):\n        if i==useind:\n            continue\n        if A[i] & (1<<bi)!=0:\n            A[i]^=A[useind]\n            \nANS=0\nfor a in A:\n    ANS^=a\n \nprint(2*ANS+XOR)"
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
