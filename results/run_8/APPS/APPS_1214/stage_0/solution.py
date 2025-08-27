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
        _SRC = "Z = 100000\n\nn = int(input())\nxx = list(map(int, input().split()))\n\n\ndef cal():\n    ans = []\n    a = 1\n    b = 1\n    s = 0\n    ls = 1\n    for x in xx:\n        while b <= Z:\n            if s < x:\n                s += b * 2 + 1\n                b += 1\n            elif s > x:\n                s -= a * 2 + 1\n                ls += a * 2 + 1\n                a += 1\n            else:\n                ans.append(ls)\n                ans.append(x)\n                ls = b * 2 + 1\n                b += 1\n                a = b\n                s = 0\n                break\n        else:\n            return\n    return ans\n\n\nans = cal()\nif ans:\n    print('Yes')\n    print(' '.join(map(str, ans)))\nelse:\n    print('No')\n"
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
