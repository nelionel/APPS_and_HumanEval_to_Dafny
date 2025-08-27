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
        _SRC = "n,k=list(map(int,input().split()))\narr=list(map(int,input().split()))\nans=arr[0]//k\nval=arr[0]%k\nfor i in range(1,n):\n    if(val==0):\n        ans+=arr[i]//k\n        val=arr[i]%k\n    else:\n        val+=arr[i]\n        if(val<k):\n            val=0\n            ans+=1\n        else:\n            ans+=val//k\n            val=val%k\nif(val!=0):\n    ans+=1\nprint(ans)\n"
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
