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
        _SRC = "n=int(input())\nl1=list(map(int,input().split()))\nl1.sort()\nl1=l1[::-1]\nans=[-1]*n\ni=0\ny=n-1\nfor j in range(n):\n    if j%2==0:\n        ans[i]=l1[j]\n        i+=1\n    else :\n        ans[y]=l1[j]\n        y-=1\nflag=0\nfor i in range(n):\n    if ans[i]>=ans[i-1]+ans[(i+1)%n]:\n        flag=1\n        break\nif flag==0:\n    print(\"YES\")\n    print(' '.join(str(x) for x in ans))\nelse :\n    print(\"NO\")"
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
