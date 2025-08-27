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
        _SRC = "N=int(input())\nA=list(map(int,input().split()))\nB=list(map(int,input().split()))\n\nA.append(A[0])\nB.append(B[0])\n\nAX=[]\nBX=[]\nfor i in range(N):\n    AX.append(A[i]^A[i+1])\n    BX.append(B[i]^B[i+1])\n\nAX+=AX+[AX[0]]\n\n# Rolling Hash\u3067\u3002\n\np=1<<30\nmod=(1<<62)+1 # Hash\u304c\u3076\u3064\u304b\u3089\u306a\u3044, p\u3068\u4e92\u3044\u306b\u7d20\u306a\u6570\u3092\u9069\u5f53\u306b\u6307\u5b9a\n\nA_TABLE=[0] # Rolling Hash\u306e\u30c6\u30fc\u30d6\u30eb. \u6700\u521d\u306f0\nB_TABLE=[0] # Rolling Hash\u306e\u30c6\u30fc\u30d6\u30eb. \u6700\u521d\u306f0\n\nfor i in range(len(AX)):\n    A_TABLE.append((p*A_TABLE[-1]%mod+AX[i])%mod) # \u30c6\u30fc\u30d6\u30eb\u3092\u57cb\u3081\u308b\n\nfor i in range(len(BX)):\n    B_TABLE.append((p*B_TABLE[-1]%mod+BX[i])%mod) # \u30c6\u30fc\u30d6\u30eb\u3092\u57cb\u3081\u308b\n\ndef hash(i,j): # [i,j)\u306e\u30cf\u30c3\u30b7\u30e5\u5024\u3092\u6c42\u3081\u308b\n    return (A_TABLE[j]-A_TABLE[i]*pow(p,j-i,mod))%mod\n\nBH=B_TABLE[-1]\nANS=[]\nfor i in range(N):\n    if hash(i,i+N)==BH:\n        ANS.append((i,A[i]^B[0]))\n\nfor a in ANS:\n    print(*a)"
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
