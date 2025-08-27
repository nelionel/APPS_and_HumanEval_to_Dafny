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
        _SRC = "n=int(input())\ninp=input().split()\nl=[]\nfor val in inp:\n\tl.append(int(val))\nl.sort()\ncount=3\nwhile(count<n and l[count]==l[count-1]):\n\tcount+=1\nif(l[2]!=l[1]):\n\tprint(count-2)\nelif(l[2]!=l[0]):\n\tprint(((count-1)*(count-2))//2)\nelse:\n\tprint((count*(count-1)*(count-2))//6)"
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
