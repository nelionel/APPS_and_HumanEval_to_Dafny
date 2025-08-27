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
        _SRC = "d,l = list(map(int,input().split()))\n\na = list(map(int,input().split()))\nletters = list(map(int,input().split()))\n\npos = [0] * (1+d)\n\nfor i,x in enumerate(a):\n    pos[i+1] = pos[i] + x\n\nres = []\ni = 1\nfor letter in letters:\n    while pos[i]<letter: i+=1\n    res.append(str(i) + \" \" + str(letter - pos[i-1]))\nprint('\\n'.join(res))\n"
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
