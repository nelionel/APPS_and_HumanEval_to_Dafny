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
        _SRC = "n, m = map(int, input().split())\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\na = [u % m for u in a]\nb = [u % m for u in b]\na.sort()\nb.sort()\npossible = set(sorted([(b[0] - u + m) % m for u in a])) # At most 2000 elements\n# O(n^2)\nfor x in possible:\n    array = [(u + x) % m for u in a]\n    if sorted(array) == b:\n        print (x)\n        break"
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
