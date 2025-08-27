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
        _SRC = "T=int(input())\n\nfor t in range(T):\n    s=input()\n    ans=0\n    L=[]\n    for i in [1,2,3,4,6,12]:\n        x=i\n        y=12//x\n        E=[]\n        for j in range(12):\n            if(j%y==0):\n                E.append(\"\")\n            E[-1]+=s[j]\n        for j in range(y):\n            c=0\n            for z in range(i):\n                if(E[z][j]=='X'):\n                    c+=1\n            if(c==i):\n                ans+=1\n                L.append(i)\n                break\n    print(ans,end=\" \")\n    for item in L:\n        print(item,end=\"x\")\n        print(12//item,end=\" \")\n    print()\n"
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
