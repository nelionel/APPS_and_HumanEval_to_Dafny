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
        _SRC = "# You lost the game.\n\nn = int(input())\ns = str(input())\n\nR = []\nb = 0\nfor i in range(n):\n    if s[i] == \"B\":\n        b += 1\n    elif b > 0:\n        R += [b]\n        b = 0\nif b > 0:\n    R += [b]\nprint(len(R))\nfor i in range(len(R)):\n    print(R[i],end=\" \")\n"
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
