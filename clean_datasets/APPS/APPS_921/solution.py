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
        _SRC = "n, w = list(map(int, input().split()))\nCup = list(map(int, input().split()))\nWater = []\nfor a in Cup:\n    Water.append((a + 1) // 2)\nres = w - sum(Water)\nif res < 0:\n    print(-1)\nelse:\n    while res > 0:\n        i = Cup.index(max(Cup))\n        num = min(res, Cup[i] - Water[i])\n        Water[i] += num\n        res -= num\n        Cup[i] = 0\n    s = str(Water[0])\n    for c in range(1, len(Water)):\n        s += \" \" + str(Water[c])\n    print(s)\n        \n"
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
