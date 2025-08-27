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
        _SRC = "s = input()\na = str()\nb = str()\nf = False\nfor i in range(len(s)):\n    if s[i] == 'e':\n        f = True\n    elif f:\n        b = b + s[i]\n    else:\n        a = a + s[i]\npos = a.index('.')\nn = int(b)\na = list(a)\nfor i in range(n):\n    if pos == len(a) - 1:\n        a.append('0')\n    a[pos], a[pos + 1] = a[pos + 1], a[pos]\n    pos += 1\nif a[-1] == '.':\n    a.pop()\nif '.' in a:\n    while a[-1] == '0':\n        a.pop()\nif a[-1] == '.':\n    a.pop()\nif '.' not in a:\n    while len(a) > 1 and a[0] == '0':\n        a.pop(0)\nfor i in range(len(a)):\n    print(a[i], end = '')\n"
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
