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
        _SRC = "import numpy as np\n\nn=int(input())\nxy=[]\nfor i in range(n):\n    xy.append(list(map(int,input().split())))\n\ndef naiseki(a,b):\n    if (a[0]*b[0]+a[1]*b[1])>0.0:\n        return True\n    else:\n        return False\n    \nans=0\n\nfor i in range(1001):\n    xl=np.cos(np.pi*2.0*i/1000.0)\n    yl=np.sin(np.pi*2.0*i/1000.0)\n    x=0\n    y=0\n    for j in range(n):\n        if naiseki([xl,yl],xy[j]):\n            x+=xy[j][0]\n            y+=xy[j][1]\n    ans=max(ans,np.sqrt(x**2+y**2))\nprint(ans)\n"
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
