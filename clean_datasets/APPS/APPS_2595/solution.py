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
        _SRC = "ans = []\nfor _ in range(int(input())):\n    a, b = list(map(int, input().split()))\n    a, b = max(a, b), min(a, b)\n    if a % b != 0:\n        ans.append(-1)\n        continue\n    x = a // b\n    cnt = 0\n    while x % 2 == 0:\n        x //= 2\n        cnt += 1\n    if x != 1:\n        ans.append(-1)\n        continue\n    ansi = (cnt - 1) // 3 + 1\n    ans.append(ansi)\nprint('\\n'.join(map(str, ans)))\n"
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
