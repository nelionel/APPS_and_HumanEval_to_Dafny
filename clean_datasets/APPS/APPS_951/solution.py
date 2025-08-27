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
        _SRC = "k = int(input())\nn = input()\ndigit = [0]*10\nfor c in n:\n    digit[int(c)]+= 1\ndsum = sum(i*digit[i] for i in range(10))\n\ni = 0\nchange = 0\nwhile dsum < k:\n    if digit[i] == 0:\n        i+= 1\n        continue\n    digit[i]-= 1\n    digit[9]+= 1\n    change+= 1\n    dsum+= 9-i\nprint(change)"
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
