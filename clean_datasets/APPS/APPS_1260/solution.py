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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\ncnt_zero, cnt_nega, cnt_nega_max, cnt_nega_max_pos = 0, 0, -1e10, -1\nused = [0]*n\n\nfor i, v in enumerate(a):\n    if v == 0:\n        cnt_zero += 1\n        used[i] = 1\n        continue\n    if v < 0:\n        cnt_nega += 1\n        if cnt_nega_max_pos == -1 or cnt_nega_max < v:\n           cnt_nega_max = v\n           cnt_nega_max_pos = i\nif cnt_nega%2 == 1:\n    used[cnt_nega_max_pos] = 1\n\nif cnt_zero == n or (cnt_zero == n-1 and cnt_nega == 1):\n    for i in range(n-1):\n        print('1', i+1, i+2)\nelse:     \n    left = -1\n    for i in range(n):\n        if used[i] == 1:\n            if left != -1: print('1', left+1, i+1)\n            left = i\n    if left != -1:\n        print('2', left+1)\n    left = -1\n    for i in range(n):\n        if used[i] == 0:\n            if left != -1: print('1', left+1, i+1)\n            left = i\n"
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
