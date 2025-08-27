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
        _SRC = "N, K = map(int, input().split())\nA = list(map(int, input().split()))\n\nans = []\nc = 2**30\nr = 2**30\nwhile r:\n    r //= 2\n    l = sum(-(-a//c)-1 for a in A)\n    if l > K:\n        c += r\n    else:\n        ans.append(c)\n        c -= r\n\nprint(ans and min(ans) or 1)"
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
