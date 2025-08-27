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
        _SRC = "n,m=list(map(int,input().split()))\nM=[[] for i in range(n)]\nfor i in range(m):\n    a,b=list(map(int,input().split()))\n    a-=1;b-=1\n    M[a].append(b)\n    M[b].append(a)\nyes=\"POSSIBLE\";no=\"IMPOSSIBLE\"\n\nfor i in M[0]:\n    if n-1 in M[i]:\n        print(yes);return\nprint(no)\n\n"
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
