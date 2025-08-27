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
        _SRC = "def get_val(x, k, y, left_val, right_val, arr):\n    x, y = y, x\n    if not arr:\n        return 0\n    if len(arr) < k:\n        if max(arr) > max(left_val, right_val):\n            return -1\n        return len(arr) * x\n    if y < x * k:\n        n = len(arr)\n        res = 0\n        while n >= k:\n            n -= k\n            res += y\n        res += n * x\n        return res\n    else:\n        if max(arr) < max(left_val, right_val):\n            return len(arr) * x\n        else:\n            return ((len(arr) - k) * x) + y\n\n\ndef solve(x, k, y, a, b):\n    def check(a, b):\n        j = 0\n        i = 0\n        while i < len(a) and j < len(b):\n            if a[i] != b[j]:\n                i += 1\n            else:\n                i += 1\n                j += 1\n        return j == len(b)\n\n    if not check(a, b):\n        return -1\n\n    j = 0\n    left_val = -1\n    arr = []\n    res = 0\n    for num in a:\n        if j == len(b) or num != b[j]:\n            arr.append(num)\n        else:\n            val = get_val(x, k, y, left_val, num, arr)\n            if val == -1:\n                return -1\n            res += val\n            arr = []\n            left_val = num\n            j += 1\n    if arr:\n        val = get_val(x, k, y, left_val, -1, arr)\n        if val == -1:\n            return -1\n        res += val\n    return res\n\n\nn, m = list(map(int, input().split()))\nx, k, y = list(map(int, input().split()))\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nprint(solve(x, k, y, a, b))\n"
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
