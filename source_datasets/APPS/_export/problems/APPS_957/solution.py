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
        _SRC = "string = input()\nnow = 0\nfor i in range(len(string)):\n    if now == 0 and string[i] == \"h\":\n        now += 1\n    if now == 1 and string[i] == \"e\":\n        now += 1\n    if now == 2 and string[i] == \"i\":\n        now += 1\n    if now == 3 and string[i] == \"d\":\n        now += 1\n    if now == 4 and string[i] == \"i\":\n        now += 1\nif now == 5:\n    print(\"YES\")\nelse:\n    print(\"NO\")\n    \n"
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
