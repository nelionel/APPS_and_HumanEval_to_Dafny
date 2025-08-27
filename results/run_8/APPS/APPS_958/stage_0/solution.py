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
        _SRC = "def check(s, k):\n    ans = 0\n    for i in range(len(s)):\n        ans += abs(ord(s[i]) - ord(k[i]))\n    return ans\n\nn, k = list(map(int, input().split()))\ns = input()\ncnt = 0\nfor i in s:\n    cnt += max(ord('z') - ord(i), ord(i) - ord('a'))\nif k > cnt:\n    print(-1)\n    return\nelse:\n    ans = ''\n    cr = 0\n    while k != 0:\n        ps1 = ord(s[cr]) - ord('a')\n        ps2 = ord('z') - ord(s[cr])\n        if ps1 > k:\n            ans += chr(ord(s[cr]) - k)\n            k = 0\n        elif ps2 > k:\n            ans += chr(ord(s[cr]) + k)\n            k = 0            \n        else:\n            if ps2 >= ps1:\n                ans += 'z'\n                k -= ps2\n            else:\n                ans += 'a'\n                k -= ps1\n        cr += 1\nans += s[len(ans):]\nprint(ans)\n#print(check(ans, s))\n"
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
