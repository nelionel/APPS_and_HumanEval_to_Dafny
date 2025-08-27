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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    digits = list(map(int,list(input())))\n    if n % 2 == 1:\n        containsOdd = False\n        for i in range(0,n,2):\n            if digits[i] % 2 == 1:\n                containsOdd = True\n        if containsOdd:\n            print(1)\n        else:\n            print(2)\n    else:\n        containsEven = False\n        for i in range(1,n,2):\n            if digits[i] % 2 == 0:\n                containsEven = True\n        if containsEven:\n            print(2)\n        else:\n            print(1)\n"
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
