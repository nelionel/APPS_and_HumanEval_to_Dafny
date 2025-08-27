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
        _SRC = "for _ in range(int(input())):\n    n, a, b = map(int, input().split())\n    s = input().strip()\n    ans = (n + 1) * b + n * a\n    \n    if '1' in s:\n        ans += 2 * a\n        s = s[s.find('1'):s.rfind('1') + 1]\n        t = [0] * (len(s) + 1)\n        for i in range(len(s)):\n            x = int(s[i])\n            t[i] = max(t[i], x)\n            t[i + 1] = max(t[i + 1], x)\n        i = 0\n        while i < len(t):\n            j = i + 1\n            while j < len(t) and t[i] == t[j]:\n                j += 1\n            if t[i]:\n                ans += b * (j - i)\n            else:\n                ans += min(b * (j - i), 2 * a) \n            i = j\n    \n    print(ans)"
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
