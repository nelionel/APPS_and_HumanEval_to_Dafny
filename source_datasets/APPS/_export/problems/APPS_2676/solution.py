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
        _SRC = "# cook your dish here\nn=int(input())\nl=[]\nfor i in range(n):\n l.append(input())\nm=int(input())\ns=input()\nc=0\nres=[s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)]\nres=list(dict.fromkeys(res))\nfor i in res:\n if i in l:\n  c=c+1\nprint(c)\n"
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
