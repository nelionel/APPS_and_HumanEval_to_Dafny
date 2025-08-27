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
        _SRC = "from collections import deque\ndef main():\n    n = int(input())\n    a = list(map(int, input().split()))\n    s = input()\n    b = []\n    for i in range(n):\n        b.append([a[i], i + 1])\n    b.sort()\n    ans = []\n    count1, count2 = 0, 0\n    c = deque([])\n    for i in range(2 * n):\n        if (s[i] == '0'):\n            ans.append(b[count1][1])\n            c.append(b[count1][1])\n            count1 += 1\n        else:\n            ans.append(c[-1])\n            c.pop()\n            count2 += 1\n    for i in range(2 * n):\n        print(ans[i], end=' ')\nmain()"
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
