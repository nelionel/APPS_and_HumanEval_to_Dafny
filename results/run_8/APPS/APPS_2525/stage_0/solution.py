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
        _SRC = "S = input()\nQ = int(input())\nbs = ''\nfs = ''\nhanten = 0\nfor i in range(Q):\n    query = list(input().split())\n    if query[0] == '1':\n        hanten += 1\n    else:\n        if query[1] == '1':\n            if hanten % 2 == 0:\n                fs += query[2]\n            else:\n                bs += query[2]\n        else:\n            if hanten % 2 == 0:\n                bs += query[2]\n            else:\n                fs += query[2]\nif hanten % 2 == 0:\n    print(fs[::-1]+S+bs)\nelse:\n    print(bs[::-1]+S[::-1]+fs)"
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
