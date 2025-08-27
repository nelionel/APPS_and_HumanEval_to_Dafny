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
        _SRC = "MOD = 1000000007\n\ndef main():\n    opts = [0] * 64\n    for i in range(64):\n        for j in range(64):\n            opts[i & j] += 1\n\n    s = input()\n    n = len(s)\n    ans = 1\n    for c in s:\n        if '0' <= c <= '9':\n            ans *= opts[ord(c) - ord('0')]\n            ans %= MOD\n        elif 'A' <= c <= 'Z':\n            ans *= opts[ord(c) - ord('A') + 10]\n            ans %= MOD\n        elif 'a' <= c <= 'z':\n            ans *= opts[ord(c) - ord('a') + 36]\n            ans %= MOD\n        elif c == '-':\n            ans *= opts[62]\n            ans %= MOD\n        else:\n            ans *= opts[63]\n            ans %= MOD\n\n    print(ans)\n\nmain()\n"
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
