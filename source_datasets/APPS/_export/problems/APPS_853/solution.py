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
        _SRC = "from math import*\nfrom random import*\n\n# input = open(file = \"input.txt\", mode = \"r\")\n# output = open(file = \"output.txt\", mode = \"w\")\n# list(map(int, input().split()))\n\nn = int(input())\nA = list(map(int, input().split()))\nz, f = 0, 0\nfor i in range(n):\n    if A[i] == 0:\n        z += 1\n    else:\n        f += 1\nif (z == 0):\n    print(-1)\n    return\nif (f // 9 == 0):\n    print(0)\nelse:\n    print (\"5\" * (f - f % 9) + \"0\" * z)"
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
