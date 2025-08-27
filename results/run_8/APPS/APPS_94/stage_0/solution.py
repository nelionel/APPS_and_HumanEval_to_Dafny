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
        _SRC = "n=int(input())\ns=input()\npw=[1]\nlast=1\nfor i in range(70):\n    if (last>1e19):\n        break\n    pw.append(last*n)\n    last=last*n\ndp=[1e19]*100\nfor i in range(100):\n    dp[i]=[1e19]*100\ndp[len(s)][0]=0\nfor i in range(len(s),-1,-1):\n    for power in range(0,len(pw)):\n        cur=''\n        for j in range(i-1,-1,-1):\n            cur=s[j]+cur\n            if (int(cur)>n or int(cur)*pw[power]>1e19):\n                break;\n            if ((cur[0]!='0' or len(cur)==1) and int(cur)<n):\n                dp[j][power+1]=min(dp[j][power+1],dp[i][power]+int(cur)*pw[power])\nprint(min(dp[0]))"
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
