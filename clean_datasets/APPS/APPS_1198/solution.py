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
        _SRC = "str=input().split()\nn=int(str[0])\nlen=int(str[1])\na=[]\nQ=[]\nF=[]\nfor i in range(0,n+1):\n\ta.append(0)\n\tQ.append(0)\n\tF.append(0)\nsum=0\nh=1\nt=0\nstr=input().split()\nfor i in range(1,n+1):\n\ta[i]=int(str[i-1])\n\tsum+=a[i]\n\t#print (sum)\n\twhile h<=t and Q[h]<=i-len:\n\t\th=h+1\n\twhile h<=t and a[i]<=a[Q[t]]:\n\t\tt=t-1\n\tt=t+1;Q[t]=i;\n\tif (i<len) :\n\t\tF[i]=0\n\telse :\n\t\tF[i]=F[i-len]+a[Q[h]]\n\tF[i]=max(F[i],F[i-1])\n\t\t\nprint(sum-F[n])\n"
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
