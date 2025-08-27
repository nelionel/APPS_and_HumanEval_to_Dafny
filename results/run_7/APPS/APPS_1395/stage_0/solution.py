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
        _SRC = "s = input()\nm = int(input())\nmn = m\nttt = 0\nt = 0\nttt = 1\nfor i in range(1,len(s)):\n    ttt = (ttt * 10) % m\nfor i in range(0,len(s)):\n    t = (t * 10 + ord(s[i]) - ord('0')) % m\nfor i in range(0,len(s)):\n    if s[i] != '0':\n        mn = min(mn,t)\n    t = t - (((ord(s[i])- ord('0')) * ttt) % m)\n    if t < 0:\n        t = t + m\n    t = (t * 10 + (ord(s[i])- ord('0'))) % m\nprint(mn)\n"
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
