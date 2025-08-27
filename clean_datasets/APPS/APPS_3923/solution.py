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
        _SRC = "ans = []\n\ndef go(base, n):\n    ans.append(base + n - 1)\n    for i in range(base, base + n - 1):\n        ans.append(i)\n\ndef solve(n, a, b, x):\n    cur_start = 1\n    y = (n - a * x) // b\n\n    for i in range(x):\n        go(cur_start, a)\n        cur_start += a\n\n    for i in range(y):\n        go(cur_start, b)\n        cur_start += b\n\nn, a, b = list(map(int, input().split()))\n\n\n\nfor x in range(0, 10 ** 6 + 1):\n    if (n - x * a) % b == 0 and n - x * a >= 0:\n        solve(n, a, b, x)\n        print(' '.join(map(str, ans)))\n        break\nelse:\n    print(-1)\n"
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
