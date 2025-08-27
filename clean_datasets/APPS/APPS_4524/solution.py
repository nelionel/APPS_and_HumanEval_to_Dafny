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
        _SRC = "def mi():\n\treturn list(map(int, input().split()))\n\n'''\n4 4\n1010\n1101\n'''\nn,m = mi()\na = list(input())\nb = list(input())\n\npb = [0]*m\n\nif b[0]=='1':\n\tpb[0] = 1\nfor i in range(1,m):\n\tif b[i]=='1':\n\t\tpb[i] = 1\n\tpb[i]+=pb[i-1]\n\nans = 0\nif m>=n:\n\tfor i in range(n):\n\t\tif a[i]=='1':\n\t\t\tans+=(pb[m-n+i]*pow(2,n-i-1,998244353))%998244353\n\t\t\tans%=998244353\n\tprint(ans%998244353)\nelse:\n\tfor i in range(n-m,n):\n\t\tif a[i]=='1':\n\t\t\tans+=(pb[i-(n-m)]*pow(2,n-1-i,998244353))%998244353\n\t\t\tans%=998244353\n\tprint(ans%998244353)\n"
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
