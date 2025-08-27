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
        _SRC = "n,m = [int(i) for i in input().split()]\nl = []\nfor i in range(n):\n    l.append(input().strip())\nwhile len(l)%2 == 0:\n    mirror = True\n    for i in range(len(l)//2):\n        if l[i] != l[len(l)-1-i]:\n            mirror = False\n            break\n    if mirror:\n        l = l[:len(l)//2]\n    else:\n        break\n\nprint(len(l))\n"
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
