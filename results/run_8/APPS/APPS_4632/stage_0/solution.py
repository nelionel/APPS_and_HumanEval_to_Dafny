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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt = int(input())\nout = []\n\nfor _ in range(t):\n    n = int(input())\n    pos = []\n    for __ in range(n):\n        pos.append(tuple(map(int, input().split())))\n    pos.sort()\n\n    currX = 0\n    currY = 0\n    s = ''\n    works = True\n    for x, y in pos:\n        if currX > x:\n            works = False\n            break\n        else:\n            s += 'R' * (x - currX)\n            currX = x\n        if currY > y:\n            works = False\n            break\n        else:\n            s += 'U' * (y - currY)\n            currY = y\n    if works:\n        out.append('YES')\n        out.append(s)\n    else:\n        out.append('NO')\nprint('\\n'.join(out))\n            \n"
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
