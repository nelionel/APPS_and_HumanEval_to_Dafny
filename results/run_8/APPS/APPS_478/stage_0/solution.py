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
        _SRC = "from sys import stdin\ninput = stdin.readline\n\nn = int(input())\ns = list(input().strip())\n\nfor i in range(26):\n    char = chr(ord('z') - i)\n    prev = chr(ord('z') - i - 1)\n\n    updated = True\n    while updated:\n        updated = False\n        for idx in range(len(s)-1, -1, -1):\n            if s[idx] == char:\n                if idx < len(s)-1 and s[idx+1] == prev:\n                    s.pop(idx)\n                    updated = True\n                elif idx > 0 and s[idx-1] == prev:\n                    s.pop(idx)\n                    updated = True\n\nprint( n - len(s))\n\n"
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
