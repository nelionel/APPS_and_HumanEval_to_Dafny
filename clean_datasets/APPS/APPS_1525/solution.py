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
        _SRC = "def check(amidakuji,w):\n    before=0\n    flag=True\n    for _ in range(w-1):\n        if amidakuji&1==1 and before==1:\n            flag=False\n            break\n        elif amidakuji&1==1:\n            before=1\n            amidakuji>>=1\n        else:\n            before=0\n            amidakuji>>=1\n    return flag\n\nfrom sys import stdin\ndef main():\n    #\u5165\u529b\n    readline=stdin.readline\n    mod=10**9+7\n    h,w,k=map(int,readline().split())\n\n    dp=[[0]*w for _ in range(h+1)]\n    dp[0][0]=1\n    for i in range(1,h+1):\n        for bit in range(1<<(w-1)):\n            if check(bit,w)==False:\n                continue\n            else:\n                for j in range(w):\n                    if j==0:\n                        if bit&1==1:\n                            dp[i][j+1]+=dp[i-1][j]\n                        else:\n                            dp[i][j]+=dp[i-1][j]\n                    elif j==w-1:\n                        if bit&1==1:\n                            dp[i][j-1]+=dp[i-1][j]\n                        else:\n                            dp[i][j]+=dp[i-1][j]\n                    else:\n                        if bit&1==1:\n                            dp[i][j-1]+=dp[i-1][j]\n                            bit>>=1\n                        else:\n                            bit>>=1\n                            if bit&1==1:\n                                dp[i][j+1]+=dp[i-1][j]\n                            else:\n                                dp[i][j]+=dp[i-1][j]\n\n                for j in range(w):\n                    dp[i][j]%=mod\n\n    print(dp[h][k-1])\n\ndef __starting_point():\n    main()\n__starting_point()"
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
