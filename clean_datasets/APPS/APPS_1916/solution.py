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
        _SRC = "n, m = list(map(int, input().split()))\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\n\npossible = [[] for i in range(n)]\n\nfor i in range(n):\n    for j in range(m):\n        possible[i].append(a[i] & b[j])\n\nimport sys\nfor answer in range(2 ** 9):\n    answer_flag = 1\n    for i in range(n):\n        flag = 0\n        for x in possible[i]:\n            if answer | x == answer:\n                flag = 1\n                break\n        if flag == 0:\n            answer_flag = 0\n            break\n    if answer_flag:\n        print(answer)\n        return\n"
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
