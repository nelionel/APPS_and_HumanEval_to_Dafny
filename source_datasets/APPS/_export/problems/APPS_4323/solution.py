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
        _SRC = "n, m = list(map(int, input().split()))\nsum_a = 0\nsum_b = 0\narr = []\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    sum_a += a\n    sum_b += b\n    arr.append(a - b)\nif sum_a <= m:\n    print(0)\nelif sum_b > m:\n    print(-1)\nelse:\n    arr.sort(reverse=True)\n    ans = 0\n    i = 0\n    while sum_a > m:\n        ans += 1\n        sum_a -= arr[i]\n        i += 1\n    print(ans)\n"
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
