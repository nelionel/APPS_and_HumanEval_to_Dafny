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
        _SRC = "n=int(input())\nmagic=int((n-1)/2)\nx = []\nfor t in range(magic, -1, -1):\n    x.append(t*'*'+'D'*(n-2*t)+t*'*')\nfor u in range(1, magic+1):\n    x.append(u*'*'+'D'*(n-2*u)+u*'*')\n\nno = 1\nne = 2\nfor i in range(n):\n    for j in range(n):\n        if (x[i][j] == 'D'):\n            print(no, end = ' ')\n            no += 2\n        else:\n            print(ne, end = ' ')\n            ne += 2\n    print()\n"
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
