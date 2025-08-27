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
        _SRC = "def __starting_point():\n\ta=[int(x) for x in input().split()]\n\tN=a[0]\n\tA=a[1]\n\tB=a[2]\n\tK=a[3]\n\ts=input()\n\tmod = 1000000009\n\tQ = pow(B*pow(A,mod-2,mod)%mod,K,mod)\n\tif Q!=1:\n\t\tD = (pow(Q,(N+1)//K,mod)-1)*pow(Q-1,mod-2,mod)%mod\n\telse:\n\t\tD = (N+1)//K\n\tans=0\n\tC = pow(A,N,mod)\n\tA=pow(A,mod-2,mod)\n\tfor i in range(K):\n\t\tif s[i]=='+':\n\t\t\tans=(ans+C*D)%mod\n\t\telse:\n\t\t\tans=(ans-C*D)%mod\n\t\tC=C*B*A%mod\n\tprint((ans%mod+mod)%mod)\n__starting_point()"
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
