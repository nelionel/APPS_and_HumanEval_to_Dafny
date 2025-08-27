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
        _SRC = "n = int(input())\n\nline = input().split()\nlst = []\nfor num in line:\n    lst.append(int(num))\n\ncnt1 = [0]\ncnt2 = [0]\nc1 = 0\nc2 = 0\n\nfor num in lst:\n    if num == 1:\n        c1 += 1\n        cnt1.append(c2)\n    else:\n        c2 += 1\n        cnt2.append(c1)\n\nw = lst[n - 1]\nans = []\nc1 = len(cnt1)\nc2 = len(cnt2)\nfor t in range(n, 0, -1):\n    s1 = 0\n    s2 = 0\n    i1 = 0\n    i2 = 0\n    l = 1\n    while i1 < c1 and i2 < c2:\n        if i1 + t >= c1 and i2 + t >= c2:\n            if l == 1 and l == w and i1 + 1 == c1 and s1 > s2:\n                ans.append((s1, t))\n            elif l == 2 and l == w and i2 + 1 == c2 and s2 > s1:\n                ans.append((s2, t))\n            break\n        elif i2 + t >= c2:\n            s1 += 1\n            l = 1\n            i1 += t\n            i2 = cnt1[i1]\n        elif i1 + t >= c1:\n            s2 += 1\n            l = 2\n            i2 += t\n            i1 = cnt2[i2]\n        else:\n            if cnt1[i1 + t] < i2 + t:\n                s1 += 1\n                l = 1\n                i1 += t\n                i2 = cnt1[i1]\n            else:\n                s2 += 1\n                l = 2\n                i2 += t\n                i1 = cnt2[i2]\n\nans.sort()\n\nprint(int(len(ans)))\nfor line in ans:\n    print(str(line[0]) + ' ' + str(line[1]))\n"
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
