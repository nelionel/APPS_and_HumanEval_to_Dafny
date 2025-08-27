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
        _SRC = "n = int(input())\n\n\ndef test(a, s):\n    k = [''] * len(a)\n    d = {}\n    for i in range(len(a)):\n        tof = True\n        if a[i] == s[:len(a[i])]:\n            if a[i] not in d:\n                d[a[i]] = 'P'\n                tof = False\n                k[i] = 'P'\n        if not tof:\n            continue\n        if a[i] == s[len(s) - len(a[i]):]:\n            if a[i] not in d or d[a[i]] == 'P':\n                d[a[i]] = 'S'\n                tof = False\n                k[i] = 'S'\n        if tof:\n            return [-1]\n    return k\n        \n\n\nk = ['', '', '', '']\na = []\nfor i in range(2 * n - 2):\n    s = input()\n    a.append(s)\n    if len(s) == 1:\n        if k[0] == '':\n            k[0] = s\n        else:\n            k[1] = s\n    if len(s) == n - 1:\n        if k[2] == '':\n            k[2] = s\n        else:\n            k[3] = s\nm = k[2] + k[0]\nr = test(a, m)\nif r != [-1]:\n    for i in r:\n        print(i, end='')\n    return\nm = k[2] + k[1]\nr = test(a, m)\nif r != [-1]:\n    for i in r:\n        print(i, end='')\n    return\nm = k[3] + k[0]\nr = test(a, m)\nif r != [-1]:\n    for i in r:\n        print(i, end='')\n    return\nm = k[3] + k[1]\nr = test(a, m)\nif r != [-1]:\n    for i in r:\n        print(i, end='')\n\n"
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
