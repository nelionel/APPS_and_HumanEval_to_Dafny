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
        _SRC = "'''input\n3\naa\njj\naa\n'''\n\ndef list_input():\n    return list(map(int,input().split()))\ndef map_input():\n    return map(int,input().split())\ndef map_string():\n    return input().split()\n \nn = int(input())\nd = {}\npos = {}\nfor _ in range(n):\n\ts = list(input())\n\ts = s[::-1]\n\tfor i in range(len(s)):\n\t\ttry:\n\t\t\td[s[i]] += 10**i\n\t\texcept:\n\t\t\td[s[i]] = 10**i\n\t\t\tpos[s[i]] = True\n\t\tif i == len(s)-1:\n\t\t\tpos[s[i]] = False\t\na = []\nb = []\nfor i in d:\n\ta.append(d[i])\n\tif pos[i]:\n\t\tb.append(d[i])\nif len(b):a.remove(max(b))\na.sort(reverse = True)\n# print(a)\nans = 0\nfor i in range(len(a)):\n\tans += (i+1)*a[i]\nprint(ans)\t\t\t\t"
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
