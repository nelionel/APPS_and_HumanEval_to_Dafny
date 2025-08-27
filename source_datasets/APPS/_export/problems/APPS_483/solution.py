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
        _SRC = "import sys, math\nn=int(input())\ns=input()\nz=list(map(int,input().split()))\nbest = 10**9\nfor i in range(len(s)-1):\n    if s[i]=='R' and s[i+1]=='L':\n        best=min(best, z[i+1]-(z[i]+z[i+1])//2)\nif best != 10**9:\n    print(best)\nelse:\n    print(-1)\n"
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
