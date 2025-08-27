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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n    \n    n, k = map(int, input().split())\n    \n    cnt = [0] * k\n    for i in range(n):\n        cnt[int(input()) - 1] += 1\n    \n    dead = 0\n    ans = 0\n    \n    for i in cnt:\n        if i & 1:\n            dead += 1\n            ans += i - 1\n        else:\n            ans += i\n    \n    if n & 1:\n        print(ans + (dead + 1) // 2)\n    else:\n        print(ans + dead // 2)\n    \n    return 0\n\nmain()"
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
