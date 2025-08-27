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
        _SRC = "from sys import maxsize \n\n# Function to find the maximum contiguous subarray \n# and print its starting and end index \ndef maxSubArraySum(a,size): \n\n\tmax_so_far = -maxsize - 1\n\tmax_ending_here = 0\n\tstart = 0\n\tend = 0\n\ts = 0\n\n\tfor i in range(0,size): \n\n\t\tmax_ending_here += a[i] \n\n\t\tif max_so_far < max_ending_here: \n\t\t\tmax_so_far = max_ending_here \n\t\t\tstart = s \n\t\t\tend = i \n\n\t\tif max_ending_here < 0: \n\t\t\tmax_ending_here = 0\n\t\t\ts = i+1\n\treturn max_so_far,start,end\n\n# \tprint(\"Maximum contiguous sum is %d\"%(max_so_far)) \n# \tprint(\"Starting Index %d\"%(start)) \n# \tprint(\"Ending Index %d\"%(end)) \n    # return max_so_far,start,end\n    \n\nn = int(input())\nlst = list(map(int,input().split()))\nt_lst = lst[:]\naaa = abs(-n//2)\nmaxi,start,end = maxSubArraySum(lst[0:aaa],aaa)\n# lst = lst[0:start]+lst[end+1:]\nl = lst[aaa:]\nM,st,en = maxSubArraySum(l,len(l))\nx = maxi+M\n\nmaxi,start,end = maxSubArraySum(t_lst,n)\nt_lst = t_lst[0:start]+t_lst[end+1:]\nM,st,en = maxSubArraySum(t_lst,len(t_lst))\ny = maxi+M\n\nprint(max(x,y))"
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
