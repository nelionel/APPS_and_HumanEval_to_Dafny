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
        _SRC = "k = int(input())\na = reversed(input())\nb = reversed(input())\n\naa = [0] * (k + 1)\nbb = [0] * (k + 1)\nfor i, x in enumerate(a):\n    aa[i] = ord(x) - 97\nfor i, x in enumerate(b):\n    bb[i] = ord(x) - 97\n\ncarry = 0\ncc = [0] * (k + 1)\nfor i in range(k + 1):\n    cc[i] = aa[i] + bb[i] + carry\n    if cc[i] >= 26:\n        carry = 1\n        cc[i] -= 26\n    else:\n        carry = 0\n\ncarry = 0\nfor i in reversed(list(range(k+1))):\n    value = carry * 26 + cc[i]\n    carry = value % 2\n    cc[i] = value // 2\n\nanswer = \"\"\nfor x in reversed(cc[:-1]):\n    answer += chr(x + 97)\nprint(answer)\n\n"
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
