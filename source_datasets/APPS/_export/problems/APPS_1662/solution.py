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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\ncount=[0]*(10**5+1)\nfor i in a:\n    count[i]+=1\nans=[]\nfor i in range(10**5+1):\n    if count[i]:\n        ans.append(i)\n        count[i]-=1\nif len(ans)!=n:\n    for i in reversed(range(10**5+1)):\n        if count[i] and ans[-1]!=i:\n            ans.append(i)\nprint(len(ans))\nprint(*ans)"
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
