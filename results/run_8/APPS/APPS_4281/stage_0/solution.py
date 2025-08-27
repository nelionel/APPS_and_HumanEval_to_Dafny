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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\na.sort()\nprev=-2\nc=0\nfor i in a:\n    dif=i-prev\n    if dif > 1:\n        prev=i+1\n        c+=1\nac=0\nlc=-2\nfor i in a:\n    if lc < i-1:\n        lc=i-1\n        ac+=1\n    elif lc == i-1:\n        lc=i\n        ac+=1\n    elif lc == i:\n        lc=i+1\n        ac+=1\nprint(c,ac)\n"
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
