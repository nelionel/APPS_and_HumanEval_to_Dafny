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
        _SRC = "def lis(a):\n    b = []\n    for c in a:\n        # if len(b) == 0 or c > b[-1]\n        if len(b) == 0 or c > b[-1]:\n            b.append(c)\n        else:\n            l = 0\n            r = len(b)\n            while l < r-1:\n                m = l+r>>1\n                # if b[m] <= c: l = m\n                if b[m] < c: l = m\n                else: r = m\n            # if b[l] <= c: l += 1\n            if b[l] < c: l += 1\n            b[l] = c\n        \n    return len(b)\n                    \n\nn = int(input())\n\na = list(map(int, input().split()))\n\nprint(lis(a))\n"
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
