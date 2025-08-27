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
        _SRC = "# coding: utf-8\nn = int(input())\na = []\nb = []\nc = []\nfor i in input().split():\n    i = int(i)\n    if i < 0:\n        a.append(i)\n    elif i == 0:\n        b.append(i)\n    else:\n        c.append(i)\nif len(c) == 0:\n    c.append(a.pop())\n    c.append(a.pop())\nif len(a)%2==0:\n    b.append(a.pop())\nprint(len(a),' '.join([str(i) for i in a]))\nprint(len(c),' '.join([str(i) for i in c]))\nprint(len(b),' '.join([str(i) for i in b]))\n"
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
