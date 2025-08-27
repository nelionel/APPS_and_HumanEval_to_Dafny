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
        _SRC = "def func(arr):\n    arr.sort()\n    ans = 0\n    for i in range(len(arr) - 1, -1, -2):\n        ans += arr[i]\n    return ans\n\ndef main():\n    n, h = map(int, input().split())\n    arr = list(map(int, input().split()))\n    for i in range(1, n + 1):\n        if func(arr[:i]) > h:\n            i -= 1\n            break\n    print(i)\n    return 0\nmain()"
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
