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
        _SRC = "a1=int(input())\na2=int(input())\nk1=int(input())\nk2=int(input())\nn=int(input())\nans1=0\nans2=0\n\nif k1<k2:\n    ans1+=min(n//k1,a1)\n    ans1+=(n-ans1*k1)//k2\nelse :\n    ans1+=min(n//k2,a2)\n    ans1+=(n-ans1*k2)//k1\nans2=max(0,n-(k1-1)*a1-(k2-1)*a2)\nprint(ans2,ans1)\n"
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
