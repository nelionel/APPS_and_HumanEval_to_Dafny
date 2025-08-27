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
        _SRC = "# python3\n\n\ndef main():\n    n = int(input())\n\n    hard, soft = 0, 0\n    while n:\n        n -= 1\n        if input().split()[1] == \"hard\":\n            hard += 1\n        else:\n            soft += 1\n\n    if hard < soft:\n        hard, soft = soft, hard\n\n    assert soft <= hard\n    side = 1\n    while side ** 2 / 2 < soft or side ** 2 / 2 + (side & 1) < hard:\n        side += 1\n\n    print(side)\n\n\nmain()\n"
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
