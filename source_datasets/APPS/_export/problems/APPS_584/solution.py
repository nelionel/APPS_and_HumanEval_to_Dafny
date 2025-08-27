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
        _SRC = "n = int(input())\nlen_out, count_in = 0, 0\nbalance, cur = 0, 0\nfor c in input():\n    if not (('a' <= c <= 'z') or ('A' <= c <= 'Z')) and cur:\n        if balance:\n            count_in += 1\n        else:\n            len_out = max(len_out, cur)\n        cur = 0\n    if c == '(':\n        balance += 1\n    elif c == ')':\n        balance -= 1\n    elif ('a' <= c <= 'z') or ('A' <= c <= 'Z'):\n        cur += 1\nif cur:\n    len_out = max(len_out, cur)\nprint(len_out, count_in)\n"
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
