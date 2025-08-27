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
        _SRC = "seq = input()\na = []\nfl = True\nz = 0\nfor i in seq:\n    if i == '<' or i == '[' or i == '{' or i == '(':\n        a.append(i)\n    elif i == '>':\n        if len(a) and a[-1] == '<': a.pop()\n        elif len(a) and a[-1] != '<':\n            a.pop()\n            z += 1\n        else:\n            fl = False\n            break\n    elif i == ')':\n        if len(a) and a[-1] == '(': a.pop()\n        elif len(a) and a[-1] != '(':\n            a.pop()\n            z += 1\n        else:\n            fl = False\n            break\n    elif i == ']':\n        if len(a) and a[-1] == '[': a.pop()\n        elif len(a) and a[-1] != '[':\n            a.pop()\n            z += 1\n        else:\n            fl = False\n            break\n    elif i == '}':\n        if len(a) and a[-1] == '{': a.pop()\n        elif len(a) and a[-1] != '{':\n            a.pop()\n            z += 1\n        else:\n            fl = False\n            break\nif len(a): fl = False\nif fl: print(z)\nelse: print('Impossible')"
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
