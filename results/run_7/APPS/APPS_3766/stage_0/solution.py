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
        _SRC = "\"\"\"\nCodeforces Round 253 Div 1 Problem A\n\nAuthor  : chaotic_iak\nLanguage: Python 3.3.4\n\"\"\"\n\ndef read(mode=2):\n    # 0: String\n    # 1: List of strings\n    # 2: List of integers\n    inputs = input().strip()\n    if mode == 0:\n        return inputs\n    if mode == 1:\n        return inputs.split()\n    if mode == 2:\n        return [int(x) for x in inputs.split()]\n\ndef write(s=\"\\n\"):\n    if isinstance(s, list): s = \" \".join(map(str,s))\n    s = str(s)\n    print(s, end=\"\")\n\n################################################### SOLUTION\nimport itertools\ncovers = itertools.product([0,1], repeat=10)\n\nn, = read()\ns = read(1)\na = [0] * 25\ncolors = \"RGBYW\"\nfor i in s:\n    a[colors.index(i[0]) * 5 + int(i[1])-1] |= 1\n\ndef check(cover):\n    nonlocal a\n    unknowns = [0] * 11\n    for i in range(25):\n        if not a[i]: continue\n        id = -1\n        if not cover[i%5]: id = 5+i//5\n        if not cover[5+i//5]:\n            if id == -1:\n                id = i%5\n            else:\n                id = 10\n        if id > -1:\n            if unknowns[id]: return False\n            unknowns[id] = 1\n    return True\n\nmn = 99\nfor i in covers:\n    if check(i):\n        mn = min(mn, sum(i))\n\nprint(mn)"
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
