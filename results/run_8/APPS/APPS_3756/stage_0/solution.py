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
        _SRC = "def main():\n    n, t = map(int, input().split())\n    s = input()\n    dot = s.find('.')\n    for i in range(dot + 1, n):\n        if s[i] > '4':\n            break\n    else:\n        print(s)\n        return\n    while t:\n        i -= 1\n        t -= 1\n        if s[i] < '4':\n            break\n    if i > dot:\n        print(s[:i], chr(ord(s[i]) + 1), sep='')\n        return\n    else:\n        l = list(s[dot - 1::-1])\n        for i, c in enumerate(l):\n            if c == '9':\n                l[i] = '0'\n            else:\n                l[i] = chr(ord(c) + 1)\n                break\n        else:\n            l.append('1')\n    print(''.join(reversed(l)))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
