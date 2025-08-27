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
        _SRC = "# You lost the game.\n\nn = int(input())\nL = list(map(int, input().split()))\n\nif n == 1:\n    if L[0] == 0:\n        print(\"UP\")\n    elif L[0] == 15:\n        print(\"DOWN\")\n    else:\n        print(\"-1\")\nelse:\n    d = L[n-2] - L[n-1]\n    if d < 0:\n        if L[n-1] == 15:\n            print(\"DOWN\")\n        else:\n            print(\"UP\")\n    else:\n        if L[n-1] == 0:\n            print(\"UP\")\n        else:\n            print(\"DOWN\")\n"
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
