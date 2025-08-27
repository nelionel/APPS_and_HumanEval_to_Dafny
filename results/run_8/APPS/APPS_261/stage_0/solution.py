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
        _SRC = "kk=0\nx = int(input())\ny = input()\nz = [i for i in range(len(y)) if y[i] == '*']\nfor i in range(0, 100):\n    for j in range(1, 100):\n        if i in z and i+j in z and i+2*j in z and i+3*j in z and i+4*j in z:\n            kk=1\nif kk==1:\n    print(\"yes\")\nelse:\n    print(\"no\")\n"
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
