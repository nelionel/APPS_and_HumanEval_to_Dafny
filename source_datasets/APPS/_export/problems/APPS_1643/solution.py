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
        _SRC = "from sys import stdin\ns=stdin.readline().strip()\ndp=[0 for i in range(len(s)+2)]\nons=[0 for i in range(len(s)+2)]\nzs=[0 for i in range(len(s)+2)]\nfor i in range(len(s)-1,-1,-1):\n    if s[i]==\"1\":\n        ons[i]+=1\n    if(i!=len(s)-1):\n        ons[i]+=ons[i+1]\nz=0\nfor i in range(len(s)-1,-1,-1):\n    if(s[i]==\"1\"):\n        dp[i]=max(1+ons[i+1],z)\n    else:\n        dp[i]=max(dp[i+1]+1,1+ons[i+1])\n        z=dp[i]\n    zs[i]=z\n\nans=\"\"    \nfor i in range(len(s)):\n    if s[i]==\"1\":\n        x=dp[i]\n        y=1+dp[i+1]\n        if x==y:\n            ans+=\"0\"\n        else:\n            ans+=\"1\"\n    else:\n        ans+=\"0\"\nprint(ans)\n"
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
