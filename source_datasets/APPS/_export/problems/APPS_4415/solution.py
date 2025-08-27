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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\na.sort()\n\ninc = list()\ndec = list()\nfor x in a:\n    if inc and inc[-1] == x:\n        if dec and dec[-1] == x:\n            print('NO')\n            return\n        dec.append(x)\n    else:\n        inc.append(x)\n\nprint('YES')\nprint(len(inc))\nfor x in inc:\n    print(x, end=' ')\nprint()\nprint(len(dec))\nfor x in reversed(dec):\n    print(x, end=' ')\nprint()"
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
