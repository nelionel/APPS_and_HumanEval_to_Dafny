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
        _SRC = "s = input()\npole = input()\nt = 0\ncount = 0\nfor i in range(len(pole)):\n    if pole[i] == s[t]:\n        t += 1\n    if t == len(s):\n        break\n    count += 1\nt -= 1\nfor i in range(len(pole) - 1, -1, -1):\n    if pole[i] == s[t]:\n        t -= 1\n    if t == -1:\n        count1 = i\n        break\nif count1 - count > 0:\n    print(count1 - count)\nelse:\n    print(0)"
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
