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
        _SRC = "import sys\n\ndef solve():\n    n = int(input())\n    s = 1000000\n    xset = set(map(int, input().split()))\n    res = set()\n    wantother = 0\n    for i in range(1, s + 1):\n        opposite = s - i + 1\n        if i in xset:\n            if opposite not in xset:\n                res.add(opposite)\n            else:\n                wantother+=1\n    wantother /= 2\n    for i in range(1, s + 1):\n        if wantother == 0: break\n        opposite = s - i + 1\n        if i not in res and opposite not in res and i not in xset and opposite not in xset:\n            res.add(i)\n            res.add(opposite)\n            wantother-=1\n\n    print(len(res))\n    return \" \".join(map(str, res))\n\n\n\n    \nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nprint(solve())"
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
