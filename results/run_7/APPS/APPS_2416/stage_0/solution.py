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
        _SRC = "def solve(n, arr):\n    xor_sum = arr[0]\n    for i in range(1, n):\n        xor_sum ^= arr[i]\n    if n % 2 == 0:\n        if xor_sum:\n            print(\"NO\")\n            return\n        else:\n            n -= 1\n    if n == 3:\n        print(1)\n        print(1, 2, 3)\n        return\n    \n    print(\"YES\")\n    print(n-2)\n    for i in range(1, n-1, 2):\n        print(i, i+1, i+2)\n    for i in range(n-4, 0, -2):\n        print(i, i+1, i+2)\n\n\nn = int(input())\narr = list(map(int, input().split()))\nsolve(n, arr)\n"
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
