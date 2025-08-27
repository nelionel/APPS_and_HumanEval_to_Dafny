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
        _SRC = "bad = ['e', 'a', 'i', 'o', 'u', 'y']\n\nn = int(input())\ns = input()\nans = ''\ni = 0\nwhile i != len(s):\n    if s[i] in bad:\n        letter = s[i]\n        pos = i\n        while i != len(s) and letter == s[i]:\n            i += 1\n        if i - pos == 2 and letter in ['e', 'o']:\n            ans += 2 * letter\n        else:\n            ans += letter\n    else:\n        ans += s[i]\n        i += 1\nprint(ans)"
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
