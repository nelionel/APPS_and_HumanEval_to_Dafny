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
        _SRC = "k = int(input())\ncodeforces = \"codeforces\"\nans = [1 for _ in range(len(codeforces))]\ni = 0\ntot = 1\nwhile tot < k:\n    tot //= ans[i]\n    ans[i] += 1\n    tot *= ans[i]\n    i += 1\n    i %= len(codeforces)\nfor i in range(len(codeforces)):\n    print(codeforces[i] * ans[i], end = \"\")\nprint()\n"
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
