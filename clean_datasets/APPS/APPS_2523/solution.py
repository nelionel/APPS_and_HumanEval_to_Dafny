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
        _SRC = "import sys\n\nreadline=sys.stdin.readline\n\ns=list(readline().strip())\nn=len(s)\nf=n%2\nmid=s[n//2]\n\nfor i in range(n//2):\n  if s[n//2-i-1]!=mid or s[(n+1)//2+i]!=mid:\n    print(((n+1)//2+i))\n    break\nelse:\n  print(n)\n  \n"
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
