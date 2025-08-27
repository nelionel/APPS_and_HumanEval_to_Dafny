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
        _SRC = "\"\"\"\nCodeforces Contest 289 Div 2 Problem C\n\nAuthor  : chaotic_iak\nLanguage: Python 3.4.2\n\"\"\"\n\n################################################### SOLUTION\n\ndef printing(num):\n    arr = num[:]\n    while len(arr) > 1 and arr[-1] == 0: arr.pop()\n    print(\"\".join(map(str, reversed(arr))))\n\ndef main():\n    n, = read()\n    last = [0]*500\n    for i in range(n):\n        b, = read()\n        last[0] += 1\n        p = 0\n        while last[p] == 10:\n            last[p] = 0\n            p += 1\n            last[p] += 1\n        p = 0\n        while sum(last) > b:\n            last[p] = 0\n            p += 1\n            k = p\n            last[k] += 1\n            while last[k] == 10:\n                last[k] = 0\n                k += 1\n                last[k] += 1\n        p = 0\n        while sum(last) < b:\n            while last[p] == 9: p += 1\n            last[p] += 1\n        printing(last)\n\n\n\n#################################################### HELPERS\n\n\n\ndef read(mode=2):\n    # 0: String\n    # 1: List of strings\n    # 2: List of integers\n    inputs = input().strip()\n    if mode == 0: return inputs\n    if mode == 1: return inputs.split()\n    if mode == 2: return list(map(int, inputs.split()))\n\ndef write(s=\"\\n\"):\n    if s is None: s = \"\"\n    if isinstance(s, list): s = \" \".join(map(str, s))\n    s = str(s)\n    print(s, end=\"\")\n\nwrite(main())"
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
