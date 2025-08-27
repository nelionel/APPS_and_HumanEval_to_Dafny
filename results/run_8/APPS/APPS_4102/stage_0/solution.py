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
        _SRC = "import sys\nimport time\n\nfor line in sys.stdin:\n    ll = len(line) - 1\n    fail = 0\n    for i in range(ll):\n        if i == ll - 1 - i:\n            if int(line[i]) not in [3, 7]:\n                fail = 1\n            continue\n        x = int(line[i])\n        y = int(line[ll - 1 - i])\n        if (x, y) not in [(3, 3), (4, 6), (6, 4), (7, 7), (8, 0), (0, 8), (5, 9), (9, 5)]:\n            fail = 1\n    if fail:\n        print(\"No\")\n    if not fail:\n        print(\"Yes\")\n"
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
