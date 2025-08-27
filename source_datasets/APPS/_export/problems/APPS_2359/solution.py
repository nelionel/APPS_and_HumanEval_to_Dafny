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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nT = int(input())\nfor _ in range(T):\n    h, c, t = list(map(int, input().split()))\n    if h + c >= 2 * t:\n        print(2)\n    else:\n        diff2 = 2*t - (h + c)\n        hDiff2 = 2*h - (h + c)\n\n        kDown = (hDiff2//diff2 - 1)//2\n        kUp = kDown + 1\n        diffDown = abs(diff2 - hDiff2/(2 * kDown + 1))\n        diffUp = abs(diff2 - hDiff2/(2 * kUp + 1))\n        if diffDown <= diffUp:\n            print(2 * kDown + 1)\n        else:\n            print(2 * kDown + 3)\n"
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
