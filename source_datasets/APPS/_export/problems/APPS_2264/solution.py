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
        _SRC = "for __ in range(int(input())):\n    n = int(input())\n    ar = []\n    for ________ in range(n):\n        ar.append(list(map(int, input().split())))\n    ar.sort(key=lambda x: x[1])\n    num1 = ar[0][1]\n    ar.sort(key=lambda x: -x[0])\n    num2 = ar[0][0]\n    print(max(0, num2 - num1))"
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
