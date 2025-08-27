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
        _SRC = "#\u5165\u529b\nn=int(input())\na=list(map(int,input().split()))\n#dp\u30c6\u30fc\u30d6\u30eb dp[i-1]\u306fi\u756a\u76ee\u306e\u7bb1\u306b\u5165\u3063\u3066\u3044\u308b\u30dc\u30fc\u30eb\u306e\u6570\ndp=[0 for i in range(n)]\n#\u521d\u671f\u6761\u4ef6\ndp[n-1]=a[n-1]\n\nfor i in range(n,0,-1):\n  num=0\n  for j in range(i*2,n+1,i):\n    num=num+dp[j-1]\n  if num%2==a[i-1]:\n    dp[i-1]=0\n  else:\n    dp[i-1]=1\n\nprint(dp.count(1))\nfor i in range(n):\n  if dp[i]==1:\n    print(i+1,end=\" \")\n    \n\n    "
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
