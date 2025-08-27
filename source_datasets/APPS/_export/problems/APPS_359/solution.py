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
        _SRC = "a,h,w=(int(x) for x in input().split())\nif h==w:\n    if a<h:\n        n=w//a\n        x=(w-a*n)/(n+1)\n        print(x)\n    elif a==h:\n        print(0)\n    else:\n        print(-1)\nelse:\n    for i in range(100):\n        if h>w:\n            w,h=h,w\n        if w>h+a*2:\n            w=w-h-a\n    if h>w:\n        w,h=h,w \n    m=h//a\n    s=(w-h)//a\n    r=0\n    if m<s or s==0:\n        for i in range(m,0,-1):\n            x=(h-a*i)/(i+1)\n            w1=w-x\n            a1=a+x\n            q=w1%a1\n            if q<0.00000001 or a1-q<0.0000001:\n                r=1\n                break\n        if r==0:\n            print(-1)\n        else:\n            print(x)\n    else:\n        for i in range(s,0,-1):\n            x=(w-h-i*a)/i\n            w1=w-x\n            a1=a+x\n            q=w1%a1\n            if q<0.00000001:\n                r=1\n                break\n        if r==0:\n            print(-1)\n        else:\n            print(x)"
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
