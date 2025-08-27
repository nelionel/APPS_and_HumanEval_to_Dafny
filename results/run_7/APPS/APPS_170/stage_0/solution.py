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
        _SRC = "n = int(input())\nk1 = list(map(int, input().split()[1:]))\nk2 = list(map(int, input().split()[1:]))\n\ni = 0\nwhile True:\n    if len(k1) == 0 or len(k2) == 0:\n        break\n    if i > 10000:\n        break\n    if k1[0] > k2[0]:\n        k1 = k1[1:] + k2[0:1] + k1[0:1]\n        k2 = k2[1:]\n    else:\n        k2 = k2[1:] + k1[0:1] + k2[0:1]\n        k1 = k1[1:]\n    i += 1\n\nif i > 10000:\n    print(-1)\nelse:\n    winner = 1\n    if len(k1) == 0:\n        winner = 2\n    print(i, winner)\n"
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
