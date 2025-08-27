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
        _SRC = "str = input()\ninpt = \"\"\nn = int(str)\nx = 0\nfor i in range(n):\n\tinpt = input()\n\t#print(inpt[0:2]+\" - \"+inpt[1:3])\n\tif(inpt[0:2] == \"++\" or inpt[1:3] == \"++\"):\n\t\tx += 1\n\t\t#print(\"x = {} plus 1\".format(x))\n\telif(inpt[0:2] == \"--\" or inpt[1:3] == \"--\"):\n\t\tx -= 1\n\t\t#print(\"x = {} minus 1\".format(x))\nprint(x)"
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
