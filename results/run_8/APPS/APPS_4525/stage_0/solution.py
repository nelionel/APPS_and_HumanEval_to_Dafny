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
        _SRC = "for _ in range(int(input())):\n    n=int(input())\n    if(n%4!=0):\n        print('NO')\n    elif(n%4==0):\n        print('YES')\n        a=[]\n        for i in range(1,n//2+1):\n            a.append(i*2)\n        s=sum(a)\n        s1=0\n        for i in range(1,n//2):\n            x=i*2-1\n            a.append(x)\n            s1+=x\n        a.append(s-s1)\n        print(*a)"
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
