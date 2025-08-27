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
        _SRC = "n = int(input())\nline = list(map(int, input().split()))\nm = dict()\nans = 0\nfor i in range(n):\n    if line[i] not in m:\n        m[line[i]] = 1\n    else:\n        m[line[i]] += 1\n    var = m[line[i]]\n    if line[i] - 1 in m:\n        var += m[line[i]-1]\n    if line[i] + 1 in m:\n        var += m[line[i]+1]\n    ans += (i+1-var) * line[i]\nx = dict()\nfor j in range(n):\n    i = n - j - 1\n    if line[i] not in x:\n        x[line[i]] = 1\n    else:\n        x[line[i]] += 1\n    var = x[line[i]]\n    if line[i] - 1 in x:\n        var += x[line[i]-1]\n    if line[i] + 1 in x:\n        var += x[line[i]+1]\n    ans -= (j+1-var) * line[i]\nprint(ans)\n\n"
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
