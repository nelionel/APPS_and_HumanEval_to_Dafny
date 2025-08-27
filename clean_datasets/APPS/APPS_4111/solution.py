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
        _SRC = "n=int(input())\narr=list(map(int,input().split()))\narr1=[]\narr2=[]\ncount1=0\ncount2=0\nfor i in range(n):\n\tif(i%2==0):\n\t\tcount1+=arr[i]\n\telse:\n\t\tcount2+=arr[i]\nans=0\ntemp1=0\ntemp2=0\nfor i in range(n):\n\tif(i%2==0):\n\t\tval1=temp1+count2-temp2\n\t\tval2=temp2+count1-temp1-arr[i]\n\t\tif(val1==val2):\n\t\t\tans+=1\n\t\ttemp1+=arr[i]\n\telse:\n\t\tval1=temp1+count2-temp2-arr[i]\n\t\tval2=temp2+count1-temp1\n\t\tif(val1==val2):\n\t\t\tans+=1\n\t\ttemp2+=arr[i]\nprint(ans)\n"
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
