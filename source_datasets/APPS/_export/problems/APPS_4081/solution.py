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
        _SRC = "x=int(input())\na=list(map(int,input().strip().split()))\ny=[]\nc=0\nf1=1\nf2=1\nl=0\nr=x-1\nop=[]\nwhile(f1 or f2):\n    if(l>r):\n        break\n    if(a[l]<c):\n        f1=0\n    if(a[r]<c):\n        f2=0\n    if(f1 and f2):\n        if(a[l]<=a[r]):\n            c=a[l]\n            l=l+1\n            op.append('L')\n        else:\n            c=a[r]\n            r=r-1\n            op.append('R')\n    elif(f1):\n        c=a[l]\n        l=l+1\n        op.append('L')\n    elif(f2):\n        c=a[r]\n        r=r-1\n        op.append('R')\nprint(len(op))\nprint(\"\".join(op))\n"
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
