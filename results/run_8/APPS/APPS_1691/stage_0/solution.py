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
        _SRC = "n, m = [int(i) for i in input().split()]\nif m > n//2:\n    m = n-m\nans = [1]\ncount = 0\nc = 1\nfor i in range(n):\n    count+=m\n    if count>n:\n        c+=1\n        count-=n\n        ans.append(ans[-1] +c)\n        c+=1\n    else:\n        ans.append(ans[-1] +c)\nans = ans[1:]\nprint(*ans)"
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
