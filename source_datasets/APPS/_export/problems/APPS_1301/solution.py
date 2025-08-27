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
        _SRC = "def ok(x,y):\n    if(len(x)!=len(y)):\n        return False\n    for i in range(len(x)):\n        if(y[i]!='.' and x[i]!=y[i]):\n            return False\n    return True\n\nn=int(input())\n\ns=input()\n\nL=['Vaporeon', 'Jolteon', 'Flareon', 'Espeon', 'Umbreon', 'Leafeon','Glaceon','Sylveon']\n\n\nfor i in range(len(L)):\n    L[i]=L[i].lower()\n\nfor item in L:\n    if(ok(item,s)):\n        print(item)\n        break\n"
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
