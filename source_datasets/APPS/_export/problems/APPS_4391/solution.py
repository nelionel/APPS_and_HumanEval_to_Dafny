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
        _SRC = "n,k=list(map(int,input().split()))\na=list(map(int,input().split()))\nprefix=[a[0]]\nfor i in range(1,n):\n    prefix.append(prefix[-1]+a[i])\nans=[]\nfor i in range(n):\n    for j in range(i+k-1,n):\n        if(i==0):\n            ans.append(prefix[j]/(j-i+1))\n        else:\n            ans.append((prefix[j]-prefix[i-1])/(j-i+1))\nprint(max(ans))"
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
