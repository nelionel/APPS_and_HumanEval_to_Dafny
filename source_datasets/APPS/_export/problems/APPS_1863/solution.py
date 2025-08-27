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
        _SRC = "import sys\n\nn=int(sys.stdin.readline())\nA=[]\nB=[]\ndiff=0\nAns=\"\"\nfor i in range(n):\n    x,y=list(map(int,sys.stdin.readline().split()))\n    if(diff+x<=500):\n        diff+=x\n        Ans+=\"A\"\n    else:\n        diff-=y\n        Ans+=\"G\"\nif(abs(diff)<=500):\n    sys.stdout.write(Ans)\nelse:\n    print(-1)\n"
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
