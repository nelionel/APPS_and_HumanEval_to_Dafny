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
        _SRC = "def main():\n    t = int(input())\n    s1 = \"one\"\n    s2 = \"two\"\n    for i in range(t):\n        s = input()\n        n = len(s)\n        count = 0\n        i = 2\n        ans = []\n        while i < n:\n            s3 = s[i - 2:i + 1]\n            if s3 == s1 or s3 == s2:\n                count += 1\n                if i + 2 < n and s[i:i + 3] == s1:\n                    ans.append(i + 1)\n                    i += 5\n                else:\n                    ans.append(i)\n                    i += 2\n            else:\n                i += 1\n        print(count)\n        for i in range(len(ans)):\n            print(ans[i], end=\" \")\n        print()\nmain()"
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
