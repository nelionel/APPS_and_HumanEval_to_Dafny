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
        _SRC = "s = input()\nt = 0\nif len(s)%2==0:\n    n = (len(s)-1)//2+1\nelse:\n    n = (len(s)-1)//2\nfor i in range(n, len(s)-1):\n    a = i\n    b = len(s)-i-1\n    if s[:a+1]==s[b:]:\n        print('YES')\n        print(s[:a+1])\n        t = 1\n        break\nif t==0:\n    print('NO')"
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
