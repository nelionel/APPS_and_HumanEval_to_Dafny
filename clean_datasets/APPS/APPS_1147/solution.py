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
        _SRC = "import math\nimport bisect\n\n\nn, x, k = list(map(int, input().split()))\na = sorted(list(map(int, input().split())))\nans = 0\n\nfor num in a:\n    l = math.ceil(num/x)*x + (k-1)*x\n    r = l + x - 1\n    l = num if l < num else l\n    # print(l, r, bisect.bisect_left(a, l), bisect.bisect_right(a, r), bisect.bisect_right(a, r) - bisect.bisect_left(a, l))\n    ans += bisect.bisect_right(a, r) - bisect.bisect_left(a, l)\n\nprint(ans)\n\n\n'''\n7 3 2\n1 3 5 9 11 16 25\n'''\n\n'''\n4 2 0\n5 3 1 7\n'''\n"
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
