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
        _SRC = "t=input()\ns=input()\nn=len(s)\nh=[0]*(n+1)\nh[0]=0\nj=0\nfa=[0]*(n+1)\nfor i in range(2,n+1) :\n    while j and s[i-1]!=s[j]:\n        #j=fa[j-1];\n        j=fa[j];\n    if s[i-1]==s[j]:\n        j+=1\n    fa[i]=j;\n#print(fa)\nl=list()\nj=fa[n]\nwhile(j>0):\n    l.append(j)\n    j=fa[j]\n\n\ntmp=t \nt=s \ns=tmp \nn=len(s)\ndp=[0]*(n)\nm=[0]*n \n'''if len(s)<len(t):\n    print(0)'''\n    \nfor i in range(len(t)-1,len(s)):\n    can=True\n    for j in range(len(t)):\n        if s[i-len(t)+1+j]=='?':\n            continue\n        if s[i-len(t)+1+j]!=t[j]:\n            can=False\n            break\n    if can:\n        dp[i]=1\n        for d in l:\n            d=len(t)-d\n            dp[i]=max(dp[i],1+dp[i-d])\n        if i-len(t)>=0:\n            dp[i]=max(dp[i],m[i-len(t)]+1)\n    m[i]=max(m[i-1],dp[i])\nprint(m[-1])\n"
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
