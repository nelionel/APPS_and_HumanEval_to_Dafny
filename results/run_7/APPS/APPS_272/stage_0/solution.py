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
        _SRC = "a = input()\nb = input()\n\nsymbols = {}\npairs = []\n\nfor i in range(len(a)):\n    if a[i] in symbols:\n        if symbols[a[i]] != b[i]:\n            print('-1')\n            break\n    elif b[i] in symbols:\n        if symbols[b[i]] != a[i]:\n            print('-1')\n            break\n    else:\n        symbols[a[i]] = b[i]\n        symbols[b[i]] = a[i]\n        if a[i] != b[i]:\n            pairs.append((a[i], b[i]))\nelse:\n    print(len(pairs))\n    for elem in pairs:\n        print(elem[0], elem[1])"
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
