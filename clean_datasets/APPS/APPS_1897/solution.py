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
        _SRC = "arr = []\nfor i in input():\n    arr.append(i)\nn = len(arr)\nres = 0\nadd = [0] * (n + 10)\nadd[n] = 1 / n\nfor i in range(n - 1, 0, -1):\n    add[i] = add[i + 1] + 1 / i\nfor i in range(n):\n    if arr[i] in ['I', 'E', 'A', 'O', 'U', 'Y']:\n        x = min(i, n - i - 1)\n        y = max(i, n - i - 1)\n        res += x + 1\n        res += (x + 1) * (add[x + 2] - add[y + 1])\n        res += (n + 1) * add[y + 1] - (n - y)\nprint(res)"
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
