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
        _SRC = "3\n\ns = input()\nalph = ''.join([chr(ord('a') + x) for x in range(26)])\nl = [[]]\nfor x in s:\n    if x not in alph:\n        l[-1].append(x)\n    else:\n        if len(l[-1]):\n            l.append([])\nl = list([''.join(x) for x in l])\nansa = 0\nansb = 0\nfor t in l:\n    if len(t) > 2 and t[-3] == '.':\n        ansb += int(t[-2:])\n        t = t[:-3]\n    ansa += int(''.join(t.split('.')))\nansa += ansb // 100\nansb %= 100\nansa = str(ansa)\nans = []\nlast = len(ansa)\nfor x in range(len(ansa) - 3, -1, -3):\n    ans.append(ansa[x:last])\n    last = x\nif last != 0:\n    ans.append(ansa[:last])\nans.reverse()\nif ansb != 0:\n    ans.append(\"%02d\" % ansb)\nprint(\".\".join(ans))\n"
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
