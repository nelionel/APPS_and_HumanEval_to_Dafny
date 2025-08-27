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
        _SRC = "N = int(input())\nA = [int(a) for a in input().split()]\n\nfor i in range(1, N):\n    if A[i] + A[i-1] == 5:\n        print(\"Infinite\")\n        break\nelse:\n    ans = 0\n    for i in range(1, N):\n        if A[i] == 2:\n            if i == 1 or A[i-2] == 2:\n                ans += 3\n            else:\n                ans += 2\n        elif A[i] == 3:\n            ans += 4\n        else:\n            if A[i-1] == 2:\n                ans += 3\n            else:\n                ans += 4\n    print(\"Finite\")\n    print(ans)\n"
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
