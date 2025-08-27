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
        _SRC = "count = int(input())\narray = list(map(int, input().split()))\n\ndiff = array[0] - array[1]\nholds = True\n\nfor index in range(1, len(array)-1):\n    if array[index] - array[index+1] != diff:\n        holds = False\n\nif holds:\n    print(array[-1] - (array[-2] - array[-1]))\nelse:\n    print(array[-1])\n\n        \n"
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
