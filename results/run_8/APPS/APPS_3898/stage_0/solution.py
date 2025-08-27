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
        _SRC = "#!/usr/bin/env python3\nn = int(input())\na = list(map(int,input().split()))\nb = list(map(int,input().split()))\nif n <= 3:\n    print('YES')\nelse:\n    a.remove(0)\n    b.remove(0)\n    i = a.index(1)\n    a = a[i:] + a[:i]\n    i = b.index(1)\n    b = b[i:] + b[:i]\n    print(['NO','YES'][a == b])\n"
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
