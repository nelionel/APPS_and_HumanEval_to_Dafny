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
        _SRC = "a,b=list(map(int,input().split()))\ndef gcd(a,b):\n    if(b==0):\n        return a\n    return gcd(b,a%b)\ndef burn(n):\n    c=0\n    while(n%2==0):\n        c+=1\n        n=n//2\n    while(n%3==0):\n        c+=1\n        n=n//3\n    while(n%5==0):\n        c+=1\n        n=n//5\n    return [c,n]\nif(a==b):\n    print(0)\nelse:\n    g=gcd(a,b)\n    c=a//g\n    d=b//g\n    l1=burn(c)\n    l2=burn(d)\n    if(l1[1]==1 and l2[1]==1):\n        print(l1[0]+l2[0])\n    else:\n        print(-1)\n"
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
