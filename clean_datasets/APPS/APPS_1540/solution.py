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
        _SRC = "n, m, k = map(int, input().split())\nchats_ = []\nfor i in range(n):\n    a = list(map(int, input().split()))\n    chats_.append(a)\nsent = [0 for i in range(n)]\nchats = [0 for i in range(m)]\nfor i in range(k):\n    a, b = map(int, input().split())\n    sent[a - 1] += 1\n    chats[b - 1] += 1\nfor i in range(n):\n    sum = 0\n    for j in range(m):\n        sum += chats_[i][j] * chats[j]\n    sum -= sent[i]\n    print(sum, end = ' ')"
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
