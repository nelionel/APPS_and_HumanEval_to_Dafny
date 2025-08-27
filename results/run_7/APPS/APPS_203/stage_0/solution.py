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
        _SRC = "n = int(input())\ns = input()\ncountr = s.count('R')\ncountd = n - countr\ncr = 0\ncd = 0\ni = 0\nnews = []\nwhile countr != 0 and countd != 0:\n    if s[i] == 'D':\n        if cd == 0:\n            cr += 1\n            countr -= 1\n            news.append('D')\n        else:\n            cd -= 1\n    else:\n        if cr == 0:\n            cd += 1\n            countd -= 1\n            news.append('R')\n        else:\n            cr -= 1\n    i += 1\n    if i >= n:\n        s = list(news)\n        news = []\n        n = len(s)\n        i = 0\n        \nif countr > 0:\n    print('R')\nelse:\n    print('D')"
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
