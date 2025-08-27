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
        _SRC = "arr = [0 for i in range(5001)]\n\n\ndef insertion_sort(n, a):\n    def modify(t):\n        while t > 0:\n            arr[t] += 1\n            t -= t & (-t)\n\n    def query(t):\n        res = 0\n        while t < 5001:\n            res += arr[t]\n            t += t & (-t)\n        return res\n\n    s = 0\n    ans = 0\n    way = 0\n\n    for i in range(n):\n        a[i] += 1\n\n    for i in range(n):\n        nonlocal arr\n        arr = [0 for j in range(5001)]\n        for j in range(i + 1, n):\n            if a[i] < a[j]:\n                continue\n            s += 1\n            tmp = 1 + 2 * query(a[j])\n            if tmp > ans:\n                ans = tmp\n                way = 1\n            elif tmp == ans:\n                way += 1\n            modify(a[j])\n\n    return s - ans, way\n\n\ndef __starting_point():\n    n = int(input())\n    a = list(map(int, input().split()))\n    result = insertion_sort(n, a)\n    print(*result)\n\n__starting_point()"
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
