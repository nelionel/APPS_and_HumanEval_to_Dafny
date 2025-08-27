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
        _SRC = "n,N,MOD,ans=int(input()),int(1e6+5),int(1e9+7),0\ncnt,pw,f=[0]*int(N),[1]*(n+1),[0]*int(N)\nfor i in range(n):\n\tpw[i+1]=pw[i]*2%MOD\nfor i in input().split():\n\tcnt[int(i)]+=1\nfor i in reversed(range(2,N)):\n\tt=sum([cnt[j] for j in range(i,N,i)])\n\tif t:\n\t\tf[i]=t*pw[t-1]%MOD\n\t\tfor j in range(i*2,N,i):\n\t\t\tf[i]=(f[i]-f[j])%MOD\n\t\tans+=i*f[i]%MOD\nprint(ans%MOD)"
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
