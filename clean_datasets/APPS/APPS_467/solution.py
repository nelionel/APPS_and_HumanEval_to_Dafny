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
        _SRC = "3\n\ns = input()\nn = len(s)\n\na, b = 0, 0\nd = dict()\nfor i in range(len(s)):\n    if s[i] in d:\n        a = d[s[i]]\n        b = i\n    d[s[i]] = i\n\nif a == b - 1:\n    print(\"Impossible\")\nelse:\n    ans = [[' '] * 13 for i in range(2)]\n    if (b - a) % 2 == 1:\n        for i in range((b - a) // 2):\n            ans[0][-(b - a) // 2 + i + 1] = s[a + i + 1]\n            ans[1][-i - 1] = s[a + i + (b - a) // 2 + 1]\n        x = -(b - a) // 2\n        y = 0\n        for i in range(b, n):\n            ans[y][x] = s[i]\n            if y == 0:\n                x -= 1\n            else:\n                x += 1\n            if x == -14:\n                y = 1\n                x = 0\n        for i in range(a):\n            ans[y][x] = s[i]\n            if y == 0:\n                x -= 1\n            else:\n                x += 1\n            if x == -14:\n                y = 1\n                x = 0\n        print(\"\".join(ans[0]))\n        print(\"\".join(ans[1]))\n    else:\n        for i in range((b - a) // 2):\n            ans[0][-(b - a) // 2 + i + 1] = s[a + i + 1]\n            ans[1][-i - 1] = s[a + i + (b - a) // 2]\n        x = -(b - a) // 2\n        y = 0\n        for i in range(b, n):\n            ans[y][x] = s[i]\n            if y == 0:\n                x -= 1\n            else:\n                x += 1\n            if x == -14:\n                y = 1\n                x = 0\n        for i in range(a):\n            ans[y][x] = s[i]\n            if y == 0:\n                x -= 1\n            else:\n                x += 1\n            if x == -14:\n                y = 1\n                x = 0\n        print(\"\".join(ans[0]))\n        print(\"\".join(ans[1]))\n\n\n\n"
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
