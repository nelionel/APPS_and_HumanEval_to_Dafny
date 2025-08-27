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
        _SRC = "def readinput():\n    n,m,x,y=list(map(int,input().split()))\n    xx=list(map(int,input().split()))\n    yy=list(map(int,input().split()))\n    return n,m,x,y,xx,yy\n\ndef main(n,m,x,y,xx,yy):\n    xx.append(x)\n    yy.append(y)\n    xx.sort()\n    yy.sort()\n    if xx[-1]<yy[0]:\n        return 'No War'\n    else:\n        return 'War'\n\ndef __starting_point():\n    n,m,x,y,xx,yy=readinput()\n    ans=main(n,m,x,y,xx,yy)\n    print(ans)\n\n__starting_point()"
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
