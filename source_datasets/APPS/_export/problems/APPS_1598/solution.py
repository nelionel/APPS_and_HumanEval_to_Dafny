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
        _SRC = "s = list(map(int, input()))\nans = []\ncnt = 0\nif s[0] == 1:\n    cnt += 1\nelse:\n    ans.append('0')\nfor i in range(1, len(s)):\n    if s[i] == 0 and s[i - 1] == 0:\n        ans.append('0')\n    elif s[i] == 1:\n        cnt += 1\n    else:\n        maba = 0\n        b = 0\n        for x in range(i, len(s)):\n            if s[x] == 1:\n                b -= 1\n            else:\n                b += 1\n            maba = max(maba, b)\n        maba = min(maba, cnt)\n        for _ in range(cnt - maba):\n            ans.append('0')\n        for _ in range(maba):\n            ans.append('1')\n        cnt = 0\n        ans.append('0')\nfor _ in range(len(s) - len(ans)):\n    ans.append('0')\nprint(''.join(ans))\n"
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
