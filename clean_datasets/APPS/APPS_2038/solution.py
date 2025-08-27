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
        _SRC = "# from bisect import bisect_left\n\n# (n) = (int(x) for x in input().split())\nn = int(input())\na = [int(_) - 1 for _ in input().split()]\n\nb = [0 for _ in a]\nfor id, v in enumerate(a):\n    b[v] = id\n\nans = []\nfor i in range(n):\n    pos = b[i]\n    target = i\n    old_v = a[target]\n    if pos == target:\n        continue\n\n    # do swap\n    b[old_v] = pos\n    b[i] = i\n    a[target] = i\n    a[pos] = old_v\n\n\n    if (abs(pos - target) * 2 >= n):\n        ans.append((pos, target))\n        continue\n    elif max(pos, target) < n // 2:\n        helper = n - 1\n        ans.append((pos, helper))\n        ans.append((target, helper))\n        ans.append((pos, helper))\n    elif min(pos, target) >= n // 2:\n        helper = 0\n        ans.append((pos, helper))\n        ans.append((target, helper))\n        ans.append((pos, helper))\n    else:\n        L = 0\n        R = n - 1\n        if pos > target:\n            (pos, target) = (target, pos)\n        ans.append((pos, R))\n        ans.append((L, R))\n        ans.append((L, target))\n        ans.append((L, R))\n        ans.append((pos, R))\n\nprint(len(ans))\nfor i in ans:\n    print(i[0] + 1, i[1] + 1)\n"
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
