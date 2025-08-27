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
        _SRC = "l = int(input())\na = [0] * (l+1)\nb = [1] * (l+1)\nst = 0\nen = 1\ncur = 0\nfor i in range(l):\n    x = input()\n    if x == 'add':\n        a[en-1] += 1\n    elif x[0] == 'f':\n        d = x.split()\n        v = int(d[1])\n        a[en] = 0\n        b[en] = v\n        en += 1\n    else:\n        en -= 1\n        a[en-1] += a[en] * b[en]\n        if a[en-1] >= 2 ** 32:\n            cur = 1\n            break\nif cur == 1 or a[0] >= 2 ** 32:\n    print('OVERFLOW!!!')\nelse:\n    print(a[0])\n\n"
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
