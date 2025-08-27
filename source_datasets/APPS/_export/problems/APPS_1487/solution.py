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
        _SRC = "s = input()\nt = input()\nsa = s.count('0')\nsb = s.count('1')\nta = t.count('0')\ntb = t.count('1')\nn = len(s)\nL = abs(sa - ta) + abs(sb - tb)\nL /= 2\nif L % 2 == 1:\n    print(\"impossible\")\nelse:\n    ans = ''\n    c = 0\n    for i in range(n):\n        if s[i] == t[i]:\n            ans += s[i]\n        else:\n            if c == 0:\n                ans += s[i]\n                c = 1\n            else:\n                ans += t[i]\n                c = 0\n    print(ans)\n"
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
