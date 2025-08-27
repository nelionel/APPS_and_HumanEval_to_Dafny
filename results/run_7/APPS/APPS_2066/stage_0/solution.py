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
        _SRC = "from collections import Counter\nimport string\n\ndef valid(o):\n    for x, y in zip(o, o[1:]):\n        if abs(ord(x) - ord(y)) == 1:\n            return False\n\n    return True\n\ndef create(c, o):\n    res = []\n    for x in o:\n        for j in range(c[x]):\n            res.append(x)\n    return res\n\nT = int(input())\nfor _ in range(T):\n    c = Counter(input())\n    o = []\n    o1 = string.ascii_lowercase[1::2] + string.ascii_lowercase[::2]\n    o2 = string.ascii_lowercase[::2] + string.ascii_lowercase[1::2]\n\n    s1 = create(c, o1)\n    s2 = create(c, o2)\n\n    if valid(s1):\n        print(''.join(s1))\n    elif valid(s2):\n        print(''.join(s2))\n    else:\n        print('No answer')\n"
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
