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
        _SRC = "s1 = input()\ns2 = input()\ns = input()\nr=''\nfor i in s:\n    if i.isalpha():\n        #print (s1.index(i.lower()))\n        if i.isupper():\n            r+= (s2[(s1.index(i.lower()))].upper())\n        else:\n            r+=(s2[(s1.index(i.lower()))])\n    else:\n        r+=(i)\nprint (r)"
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
