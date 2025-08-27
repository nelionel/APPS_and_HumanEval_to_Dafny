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
        _SRC = "k=int(input())\n\nL={}\ns=\".123456789\"\nfor item in s:\n    L[item]=0\nfor i in range(4):\n    s=input()\n    for item in s:\n        L[item]+=1\n\ns=\"123456789\"\ndone=True\nfor item in s:\n    if(L[item]>2*k):\n        print(\"NO\")\n        done=False\n        break\nif(done):\n    print(\"YES\")\n"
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
