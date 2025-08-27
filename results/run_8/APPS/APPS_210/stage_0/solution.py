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
        _SRC = "from sys import stdin\n\nn = int(input())\na = [int(x) for x in input().split()]\n\nf = False\nfor i in range(len(a)):\n    if a[i] != 0:\n        ln = i\n        f = True\n        break\nif not f:\n    print('NO')\nelse:\n    print('YES')\n    l = 0\n    i = ln + 1\n    ans = []\n    while i < len(a):\n        if a[i] == 0:\n            i += 1\n        else:\n            ans.append((l+1, i))\n            l = i\n            i += 1\n    if l < len(a):\n        ans.append((l+1, i))\n    print(len(ans))\n    for i in ans:\n        print(i[0],i[1])\n\n"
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
