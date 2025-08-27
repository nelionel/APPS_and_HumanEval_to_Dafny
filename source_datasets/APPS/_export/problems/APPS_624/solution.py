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
        _SRC = "n,k,m = list(map(int,input().split()))\nai = list(map(int,input().split()))\nai.sort()\nn2 = n\nnum = sum(ai)\nans = 0.0\ni = 0\nwhile n2 > 0 and m > -1:\n    num2 = (num + min(m,n2 * k)) / n2\n    ans = max(ans,num2)\n    num -= ai[i]\n    i += 1\n    n2 -= 1\n    m -= 1\nprint(ans)\n"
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
