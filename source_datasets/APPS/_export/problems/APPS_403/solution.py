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
        _SRC = "import sys,math\nn,x,y=list(map(int,input().split()))\nz=list(map(int,input().split()))\nz.sort()\nans=0\nfor i in range(n):\n    if z[i]%2==0:\n        if x>=z[i]//2:\n            x-=z[i]//2\n            ans+=1\n        else:\n            z[i]-=x*2\n            x=0\n            y-=z[i]\n            if y>=0:\n                ans+=1\n            else:\n                break\n    else:\n        if x>=z[i]//2 and y>=1:\n            x-=z[i]//2\n            ans+=1\n            y-=1\n        elif x>=z[i]//2+1:\n            x-=z[i]//2+1\n            ans+=1\n        else:\n            z[i]-=x*2\n            x=0\n            y-=z[i]\n            if y>=0:\n                ans+=1\n            else:\n                break\nprint(ans)\n            \n            \n        \n            \n        \n        \n    \n    \n\n\n\n"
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
