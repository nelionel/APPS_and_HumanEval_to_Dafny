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
        _SRC = "n = int(input())\ns = input()\n\nnum = '0123456789'\nstate = [0]*(10)\nfor i in s:\n    if i in num:\n        state[int(i)] = 0\n    else:\n        if i=='L':\n            for j in range(10):\n                if state[j]==0:\n                    state[j] = 1\n                    break\n        else:\n            for j in range(9, -1, -1):\n                if state[j] == 0:\n                    state[j] = 1\n                    break\n\nfor i in state:\n    print(i, end='')\n        \n"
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
