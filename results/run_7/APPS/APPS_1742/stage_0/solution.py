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
        _SRC = "n, m = list(map(int, input().split()))\nline = list(map(int, input().split()))\n\npairs = set()\nfor i in range(m):\n    a, b = list(map(int, input().split()))\n    pairs.add((a,b))\n\nreq = [line.pop()]\n\nout = 0\nwhile line != []:\n    nex = line.pop()\n    works = True\n    for pers in req:\n        if not (nex, pers) in pairs:\n            works = False\n            break\n    if works:\n        out += 1\n    else:\n        req.append(nex)\n\nprint(out)\n        \n"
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
