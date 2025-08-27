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
        _SRC = "s = input()\n\nl = []\nt = 0\n\nfor i in range(len(s)):\n    if len(l) > 0:\n        if s[i] == l[-1]:\n            l.pop()\n            t += 1\n        else:\n            l.append(s[i])\n    else:\n        l.append(s[i])\n\nif t % 2 == 0:\n    print(\"No\")\nelse:\n    print(\"Yes\")\n"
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
