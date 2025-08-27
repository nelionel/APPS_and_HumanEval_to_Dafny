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
        _SRC = "n, k = map(int, input().split())\n\nss = []\n\nr = [0, 0, 0]\n\nt = 0\n\nPASSENGERS = ('x', 'P', 'S')\n\n# - is 0\n# . is 1\n# P is 10\n# S is 11\n\nfor i in range(n):\n    s = input()\n    for c in s:\n        ss.append(c)\n    ss.append('\\n')\n\nfor i in range(len(ss)):\n    if ss[i] == '.':\n        rank = 0\n        if i > 0 and ss[i-1] == 'S': rank += 1\n        if i+1 < len(ss) and ss[i+1] == 'S': rank += 1\n        ss[i] = str(rank)\n        r[rank] += 1\n\nif k > r[0]:\n    k -= r[0]\n    if k > r[1]:\n        k -= r[1]\n        r[2] = k\n    else:\n        r[1] = k\n        r[2] = 0\nelse:\n    r[0] = k\n    r[1] = 0\n    r[2] = 0\n\ni = 0\nwhile r[0] > 0:\n    while ss[i] != '0':\n        i += 1\n    ss[i] = 'x'\n    r[0] -= 1\n\ni = 0\nwhile r[1] > 0:\n    while ss[i] != '1':\n        i += 1\n    ss[i] = 'x'\n    r[1] -= 1\n\ni = 0\nwhile r[2] > 0:\n    while ss[i] != '2':\n        i += 1\n    ss[i] = 'x'\n    r[2] -= 1\n\nfor i in range(len(ss)):\n    if ss[i] in ('0', '1', '2'):\n        ss[i] = '.'\n\nfor i in range(len(ss)):\n    if ss[i] == 'S':\n        if i > 0 and (ss[i-1] in PASSENGERS):\n            t += 1\n        if i+1 < len(ss) and (ss[i+1] in PASSENGERS):\n            t += 1\n\nprint(t)\nprint(''.join(ss))"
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
