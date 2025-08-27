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
        _SRC = "n = int(input())\nv = list(map(int, input().split()))\nodd = [0] * (10 ** 5 + 5)\neven = [0] * (10 ** 5 + 5)\nfor i in range(n):\n    if i % 2 == 0:\n        even[v[i]] += 1\n    else:\n        odd[v[i]] += 1\nsum_odd = sum(odd)\nsum_even = sum(even)\nans = sum_odd + sum_even\nmax_odd = max(odd)\nmax_even = max(even)\nif odd.index(max_odd) != even.index(max_even):\n    print(sum_odd + sum_even - max_even - max_odd)\nelse:\n    odd.sort()\n    even.sort()\n    if odd[-1] - odd[-2] > even[-1] - even[-2]:\n        ans -= odd[-1] + even[-2]\n    else:\n        ans -= odd[-2] + even[-1]\n    print(ans)"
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
