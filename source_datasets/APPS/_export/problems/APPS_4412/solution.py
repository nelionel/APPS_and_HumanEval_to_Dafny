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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nq=int(input())\nfor testcase in range(q):\n    n=int(input())\n    A=sorted(set(map(int,input().split())),reverse=True)\n    L=len(A)\n\n    #print(A)\n    ANS=A[0]\n    for i in range(L):\n        NOW0=A[i]\n        NOW1=0\n\n        flag=0\n        for j in range(i+1,L):\n            if NOW0%A[j]!=0:\n                NOW1=A[j]\n                ANS=max(ANS,NOW0+NOW1)\n\n                for k in range(j+1,L):\n                    if NOW0%A[k]!=0 and NOW1%A[k]!=0:\n                        ANS=max(ANS,NOW0+NOW1+A[k])\n                        #print(\"!\",ANS)\n                        break\n\n                break\n\n    print(ANS)\n        \n\n"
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
