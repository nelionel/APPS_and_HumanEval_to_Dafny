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
        _SRC = "# cook your dish here\ndef ans(n,a,b):\n    if n == act:\n        return 0\n    if dp[n][a][b] != -1:\n        return dp[n][a][b]\n    if l[n] == \"0\":\n        dp[n][a][b]\n        return ans(n+1,a+1,b)\n    elif l[n] == \"1\":\n        dp[n][a][b] = ans(n+1,a,b+1)\n        return ans(n+1,a,b+1)\n    elif l[n] == \"?\":\n        dp[n][a][b] = min((a-l1[n]+1)*x -(a+1) + ans(n+1,a+1,b),(b-l2[n]+1)*y -(b+1) + ans(n+1,a,b+1))\n        return(min((a-l1[n]+1)*x -(a+1) + ans(n+1,a+1,b),(b-l2[n]+1)*y -(b+1) + ans(n+1,a,b+1)))\n    else:\n        dp[n][a][b] = ans(n+1,a,b)\n        return ans(n+1,a,b)\n\nl = str(input())\nx,y = map(int,input().split())\ndp = [[[-1 for i in range(101)]for j in range(101)]for k in range(101)]\nl1 = []\nl2 = []\nc = 0\nk = 0\nfor i in l:\n    if i == \"1\":\n        c+=1\n    if i == \"0\":\n        k+=1\n    l1.append(k)\n    l2.append(c)\nact = len(l)\ndd = ans(0,0,0)\nprint(dd)\n\n        \n    \n\n"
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
