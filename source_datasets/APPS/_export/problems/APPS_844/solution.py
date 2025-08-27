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
        _SRC = "'''input\n8\n11010111\n'''\nn = int(input())\ns = input()\na = [0]\nd = {0:0}\nfor i in range(n):\n    if s[i] == '1': a.append(a[-1]+1)\n    else: a.append(a[-1]-1)\n    if a[i+1] not in d: d[a[i+1]] = i+1\nans = 0\nfor i in range(1,n+1):\n    ans = max(ans,i-d[a[i]])\nprint(ans)   "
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
