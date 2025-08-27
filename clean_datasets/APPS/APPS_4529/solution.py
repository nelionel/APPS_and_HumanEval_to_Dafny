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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    s = input()\n    balance = 0\n    index = {0: 1}\n    ans = [10**9]\n    i = 1\n    for x in s:\n        if x == 'U':\n            balance += 10 ** 9\n        elif x == 'D':\n            balance -= 10 ** 9\n        elif x == 'L':\n            balance += 1\n        else:\n            balance -= 1\n        if balance in index:\n            ans = min(ans, [i + 1 - index[balance], index[balance], i])\n        index[balance] = i + 1\n        i += 1\n    if ans[0] == 10 ** 9:\n        print(-1)\n    else:\n        print(ans[1], ans[2])\n"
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
