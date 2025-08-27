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
        _SRC = "tmp = list(map(int,input().split()))\nn,k = tmp[0],tmp[1]\na = list(map(int,input().split()))\n\ncur = a[0]\nw = 0\nOK = False\nfor i in range(1,10000):\n    op = a[i]\n    if cur > op:\n        a.append(op)\n        w += 1\n    else:\n        cur = op\n        a.append(cur)\n        w = 1\n    if w >= k:\n        OK = True\n        break\nif OK:\n    print(cur)\nelse:\n    print(max(a))"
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
