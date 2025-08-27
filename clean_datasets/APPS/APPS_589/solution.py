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
        _SRC = "res = 1\nstarted = False\nseen = set()\ncodes = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'])\nfor ch in input():\n\tif ch == '?':\n\t\tif started:\n\t\t\tres *= 10\n\t\telse:\n\t\t\tres *= 9\n\telif (ch in codes) and (ch not in seen):\n\t\tif not started:\n\t\t\tres *= len(codes) - len(seen) - 1\n\t\telse:\n\t\t\tres *= len(codes) - len(seen)\n\t\tseen.add(ch)\n\tstarted = True\nprint(res)\n"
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
