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
        _SRC = "\"\"\"\nCodeforces Contest 266 Div 2 Problem B\n\nAuthor  : chaotic_iak\nLanguage: Python 3.3.4\n\"\"\"\n\ndef ceildiv(a,b):\n    return a//b + (1 if a%b else 0)\n\ndef main():\n    n,a,b = read()\n    s = 6*n\n    if a*b >= s:\n        print(a*b)\n        print(a,b)\n        return\n    t = int((6*n) ** .5)\n    tgt = 9001*n\n    tgta = 0\n    tgtb = 0\n    for i in range(1, t+1):\n        c = ceildiv(s,i)\n        if a <= i and b <= c:\n            if tgt > i*c:\n                tgt = i*c\n                tgta = i\n                tgtb = c\n        if b <= i and a <= c:\n            if tgt > i*c:\n                tgt = i*c\n                tgtb = i\n                tgta = c\n    print(tgt)\n    print(tgta,tgtb)\n\n################################### NON-SOLUTION STUFF BELOW\n\ndef read(mode=2):\n    # 0: String\n    # 1: List of strings\n    # 2: List of integers\n    inputs = input().strip()\n    if mode == 0: return inputs\n    if mode == 1: return inputs.split()\n    if mode == 2: return list(map(int, inputs.split()))\n\ndef write(s=\"\\n\"):\n    if s is None: s = \"\"\n    if isinstance(s, list): s = \" \".join(map(str, s))\n    s = str(s)\n    print(s, end=\"\")\n\nwrite(main())"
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
