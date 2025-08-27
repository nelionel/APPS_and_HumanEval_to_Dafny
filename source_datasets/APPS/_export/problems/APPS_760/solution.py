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
        _SRC = "3\n\nimport sys\n\ns = sys.stdin.readline().strip()\nk = int(sys.stdin.readline())\ns += '*' * k\n\ndef is_tandem(s):\n    # print(s)\n    n = len(s) // 2\n    a, b = s[:n], s[n:]\n    for i in range(n):\n        if a[i] == '*' or b[i] == '*': continue\n        if a[i] != b[i]:\n            return False\n    return True\n\nl = 0\nfor i in range(len(s)):  # Beginning of tandem\n    for n in range(2, len(s) - i + 1, 2):  # Length of tandem\n        if is_tandem(s[i:i+n]):\n            l = max(l, n)\nprint(l)\n"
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
