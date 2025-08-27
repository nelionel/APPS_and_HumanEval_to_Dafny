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
        _SRC = "def go():\n    from collections import Counter\n    n = int(input())\n    a = [i for i in input()]\n    b = [i for i in input()]\n    if Counter(a) != Counter(b):\n        return -1\n    i = 0\n    o = []\n    for i in range(n):\n        if a[i] == b[i]:\n            continue\n        else:\n            j = i + 1\n            while j < n and a[j] != b[i]:\n                j += 1\n            for k in range(j, i, -1):\n                a[k], a[k - 1] = a[k - 1], a[k]\n                o.append(k)\n    print(len(o))\n    return ' '.join(str(i) for i in o)\n\nprint(go())\n"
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
