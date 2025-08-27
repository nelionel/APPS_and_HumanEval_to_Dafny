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
        _SRC = "s=[]\ns.append(\"qwertyuiop\")\ns.append(\"asdfghjkl;\")\ns.append(\"zxcvbnm,./\")\n\nx=input()\ny=input()\n\nfor item in y:\n    for i in range(3):\n        for j in range(len(s[i])):\n            if(s[i][j]==item):\n                if(x=='R'):\n                    print(s[i][j-1],end=\"\")\n                else:\n                    print(s[i][j+1],end=\"\")\nprint()\n                    \n"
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
