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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt = int(input())\nfor _ in range(t):\n    input()\n    l = list(map(int,input().split()))\n\n    bad = False\n    \n    curr = 0\n    for v in l:\n        curr += v\n        if curr <= 0:\n            bad = True\n            break\n\n    l.reverse()\n    curr = 0\n    for v in l:\n        curr += v\n        if curr <= 0:\n            bad = True\n            break\n\n    if bad:\n        print('NO')\n    else:\n        print('YES')\n"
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
