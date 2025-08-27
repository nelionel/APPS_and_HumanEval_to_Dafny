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
        _SRC = "def main():\n    from sys import stdin\n    k, n = map(int, stdin.readline().split())\n    a = list(map(int, stdin.readline().split()))\n    b = list(map(int, stdin.readline().split()))\n    res = set()\n    for i in range(k):\n        # putting b[0] on place i\n        our = set()\n        curr = b[0]\n        for j in range(i, -1, -1):\n            our.add(curr)\n            curr -= a[j]\n        first = curr\n        good = True\n        curr = b[0]\n        for j in range(i + 1, k):\n            curr += a[j]\n            our.add(curr)\n        for elem in b:\n            if elem not in our:\n                good = False\n                break\n        if good:\n            res.add(first)\n    print(len(res))\n    \n    \nmain()"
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
