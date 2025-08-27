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
        _SRC = "s=input()\nn=len(s)\na=[]\ncurr=0\nfor i in range(n):\n    if s[i]==\"a\":\n        curr+=1\n    elif s[i]==\"b\":\n        a.append(curr)\n        curr=0\nif curr>0:\n    a.append(curr)\nprod=1\nfor i in range(len(a)):\n    prod*=(a[i]+1)\n    prod=prod%1000000007\nprint(prod-1)"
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
