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
        _SRC = "n=int(input())\na=list(map(int,input().split(' ')))\n\ntemp_sgn=1\nsgns=[]\ncurr_sum=0\nfor i in range(n):\n\tif(curr_sum>=a[n-i-1]):\n\t\tsgns.append(1)\n\t\tsgns.append(-1)\n\t\tcurr_sum-=a[n-i-1]\n\telse:\n\t\tsgns.append(-1)\n\t\tsgns.append(1)\n\t\tcurr_sum-=a[n-i-1]\n\t\tcurr_sum*=-1\nsgns.reverse()\nans=[]\nfor i in range(2*n):\n\tif(i%2==0):\n\t\tans.append(temp_sgn*sgns[i])\n\telse:\n\t\ttemp_sgn*=sgns[i]\nfor x in ans:\n\tif(x==1):\n\t\tprint('+',end='')\n\telse:\n\t\tprint('-',end='')\n\n"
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
