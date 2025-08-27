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
        _SRC = "n,p = list(map(int,input().split()))\ntemp = [input() for i in range(n)]\nnum = 0\nnum2 = 0\nfor i in range(n-1,-1,-1):\n    if temp[i] == \"halfplus\":\n        num *= 2\n        num += 1\n        num2 += num/2*p\n    else:\n        num2 += num*p\n        num *= 2\nprint(int(num2))\n        \n        \n"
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
