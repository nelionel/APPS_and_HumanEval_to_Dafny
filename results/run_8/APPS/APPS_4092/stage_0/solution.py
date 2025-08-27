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
        _SRC = "from sys import stdin\n\ntt = 1\n\nfor loop in range(tt):\n\n    dic = {}\n    dic[0] = 1\n\n    n = int(stdin.readline())\n\n    a = list(map(int,stdin.readline().split()))\n    now = 0\n    ans = 0\n\n    for i in a:\n        now += i\n        if now in dic:\n            ans += 1\n            dic = {}\n            dic[0] = 1\n            now = i\n            \n        dic[now] = 1\n\n    print (ans)"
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
