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
        _SRC = "s = input()\nk = int(input())\nc = 0\np = 0\nhas_star = False\nfor i in range(len(s)):\n    if s[i] in ['*', '?']:\n        if s[i] == '*':\n            has_star = True\n        c -= 1\n    else:\n        p += 1\n        c += 1\nif k < c:\n    print(\"Impossible\")\nelif (not has_star) and (k > p):\n    print(\"Impossible\")\nelse:\n    signs_to_add = k - c\n    ans = \"\"\n    for i in s:\n        if signs_to_add == 0:\n            if i not in ['*', '?']:\n                ans += i\n            else:\n                ans = ans[:-1]\n            continue\n        if i == '?':\n            signs_to_add -= 1\n        elif i == '*':\n            signs_to_add -= 1\n            while signs_to_add > 0:\n                ans += ans[-1]\n                signs_to_add -= 1\n        else:\n            ans += i\n    print(ans)\n\n"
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
