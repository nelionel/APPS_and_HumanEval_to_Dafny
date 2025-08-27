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
        _SRC = "for i in range(int(input())):\n    n=int(input())\n    l1=list(map(int,input().split()))\n    type1=0\n    type2=0\n    ans=0\n    for item in l1:\n        if item%3==0:\n            ans+=1\n        elif item%3==1:\n            type1+=1\n        else :\n            type2+=1\n    x=min(type1,type2)\n    ans+=x\n    type1-=x\n    type2-=x\n    ans+=(type1//3+type2//3)\n    print(ans)"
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
