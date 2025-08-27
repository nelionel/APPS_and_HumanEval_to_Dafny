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
        _SRC = "import math\nimport sys\nn=int(input())\ns=int(input())\nl=n-s\ndef f(b):\n    t=0\n    u=n\n    while u!=0:\n        t+=u%b\n        u=u//b\n    return t\nN=math.ceil(math.sqrt(n)+2)\nT=10**12\nif l<0:\n    print(-1)\n    return\nif l==0:\n    print(n+1)\n    return\nfor i in range(1,N):\n    if l%i==0:\n        j=i+1\n        if f(j)==s and T>j:\n            T=j\n        elif f((l//i)+1)==s and T>((l//j)+1):\n            T=(l//i)+1\nif T==10**12:\n    print(-1)\n    return\nprint(T)"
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
