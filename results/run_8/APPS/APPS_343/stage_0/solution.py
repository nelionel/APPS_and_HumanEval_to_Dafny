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
        _SRC = "def read_data():\n    n, k, p, x, y = map(int, input().split())\n    As = list(map(int, input().split()))\n    return n, k, p, x, y, As\n\ndef solve(n, k, p, x, y, As):\n    '''median (As + Bs) >= y\n    sum(As + Bs) <= x\n    1 <= Bi <= p\n    '''\n    middle = n // 2\n    As.sort(reverse=True)\n    sumA = sum(As)\n    minSum = sumA + 1 * (n - k)\n    if minSum > x:\n        return ['-1']\n    num_a_over_y = len([1 for a in As if a >= y])\n    if num_a_over_y > middle:\n        return ['1'] * (n - k)\n    min_num_y = middle + 1 - num_a_over_y\n    if min_num_y > n - k:\n        return ['-1']\n    minSum2 = sumA + min_num_y * y + (n - k - min_num_y) * 1\n    if minSum2 > x:\n        return ['-1']\n    return [str(y)] * min_num_y + ['1'] * (n - k - min_num_y)\n\ndef __starting_point():\n    n, k, p, x, y, As = read_data()\n    seq = solve(n, k, p, x, y, As)\n    print(' '.join(seq))\n__starting_point()"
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
