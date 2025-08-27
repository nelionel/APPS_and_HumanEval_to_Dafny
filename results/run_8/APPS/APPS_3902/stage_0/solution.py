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
        _SRC = "s = input()\ns = s[5:]\n\nif len(s) < 2:\n    print(0)\nelif len(s) == 2:\n    print(1)\n    print(s)\nelif len(s) == 3:\n    print(2)\n    for suff in sorted([s, s[-2:]]):\n        print(suff)\nelse:\n    D = [[False for _ in range(2)] for _ in range(len(s))]\n\n    suffixes = { s[-2:], s[-3:] }\n\n    D[-2][0] = True\n    D[-3][1] = True\n\n    for i in range(len(s) - 4, -1, -1):\n        if (s[i:i+2] != s[i+2:i+4] and D[i+2][0]) or D[i+2][1]:\n            D[i][0] = True\n            suffixes |= { s[i:i+2] }\n        if (i <= len(s) - 6 and s[i:i+3] != s[i+3:i+6] and D[i+3][1]) or D[i+3][0]:\n            D[i][1] = True\n            suffixes |= { s[i:i+3] }\n\n    print(len(suffixes))\n    for suffix in sorted(suffixes):\n        print(suffix)\n"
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
