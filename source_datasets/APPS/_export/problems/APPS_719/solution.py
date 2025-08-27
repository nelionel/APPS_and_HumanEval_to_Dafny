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
        _SRC = "from collections import defaultdict\nk = int(input())\n\nd = defaultdict(list)\n\nfor i in range(10):\n    d[(1, i)].append(i)\n\nmx = 10\npw = 1\nfor digs in range(2, mx):\n    pw *= 10\n    for sm in range(11):\n        for curr in range(10):\n            for num in d[(digs-1, sm-curr)]:\n                d[(digs, sm)].append( curr*pw + num )\n\nperfects = sorted(d[(mx-1, 10)])\n#print(len(perfects))\nprint(perfects[k-1])\n"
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
