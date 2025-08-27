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
        _SRC = "n, k = list(map(int, input().split()))\na = list(map(int, input().split()))\nlibrary = []\nmoney = 0\nfor i in range(len(a)):\n    if a[i] not in library:\n        money += 1\n        if len(library) < k:\n            library.append(a[i])\n        else:\n            curmin = n\n            curindex = 0\n            found = [n] * len(library)\n            for j in range(len(a[i+1::])):\n                if (a[i+j+1] in library) and (found[library.index(a[i+j+1])]==n):\n                    found[library.index(a[i+j+1])] = j\n            library[found.index(max(found))] = a[i]\nprint(money)\n"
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
