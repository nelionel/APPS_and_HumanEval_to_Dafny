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
        _SRC = "n,k=map(int,input().split())\nlow=1\nhigh=n\nimport sys\nwhile low<=high:\n    mid=(low+high)//2\n    if mid*(mid+1)//2 -(n-mid)>k:\n        high=mid-1\n    elif mid*(mid+1)//2-(n-mid)==k:\n        print(n-mid)\n        return\n    else :\n        low=mid+1"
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
