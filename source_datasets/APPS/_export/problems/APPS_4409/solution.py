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
        _SRC = "def main():\n    n = int(input())\n    arr = list(map(int, input().split()))\n    dct = {}\n    k = -1\n    m = 0\n    for i in range(n):\n        try: dct[arr[i]] += 1\n        except: dct[arr[i]] = 1\n        if dct[arr[i]] > m:\n            m = dct[arr[i]]\n            k = arr[i]\n    \n    print(n - m)\n    \n    for i in range(n):\n        if arr[i] == k:\n            for j in range(i - 1, -1, -1):\n                if arr[j] > k: print(2, j + 1, j + 2)\n                else: print(1, j + 1, j + 2)\n            break\n    \n    while i != n:\n        if arr[i] > k: print(2, i + 1, i)\n        if arr[i] < k: print(1, i + 1, i)\n        i += 1\n    return 0\n\nmain()"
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
