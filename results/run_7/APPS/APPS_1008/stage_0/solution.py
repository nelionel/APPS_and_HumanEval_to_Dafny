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
        _SRC = "def check(pali):\n    for i in range(len(pali) // 2):\n        if pali[i] != pali[-i - 1]:\n            return False\n\n    return True\n\n\ndef __starting_point():\n    s = input()\n    k = int(input())\n\n    if len(s) % k != 0:\n        print('NO')\n        return\n\n    step = len(s) // k\n    for i in range(k):\n        if not check(s[i * step: (i + 1) * step]):\n            print('NO')\n            return\n\n    print('YES')\n__starting_point()"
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
