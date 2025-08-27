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
        _SRC = "n, pos, l, r = map(int, input().split())\n\nif l > 1 and r < n:\n    if l <= pos and pos <= r:\n        if pos - l < r - pos:\n            print(pos - l + 1 + r - l + 1)\n        else:\n            print(r - pos + 1 + r - l + 1)\n    elif pos > r:\n        print(pos - r + 1 + r - l + 1)\n    else:\n        print(l - pos + 1 + r - l + 1)\nelif l == 1 and r < n:\n    print(int(abs(pos - r)) + 1)\nelif l > 1 and r == n:\n    print(int(abs(pos - l)) + 1)\nelse:\n    print(0)"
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
