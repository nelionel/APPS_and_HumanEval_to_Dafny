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
        _SRC = "#!/usr/bin/env python\nimport sys\ninput = sys.stdin.readline\n\n\ndef cnt(s):\n    l = [[s[0], 1]]\n    for c in s[1:]:\n        if l[-1][0] == c:\n            l[-1][1] += 1\n        else:\n            l.append([c, 1])\n    return l\n\n\ndef cmp(sc, tc):\n    if len(tc) != len(sc):\n        # print(f'sc = {sc}, tc = {tc}')\n        return False\n    for i in range(len(tc)):\n        if tc[i][0] != sc[i][0] or tc[i][1] < sc[i][1]:\n            # print(f'sc = {sc}, tc = {tc}, i = {i}')\n            return False\n    return True\n\n\nfor _ in range(int(input())):\n    s, t = input().strip(), input().strip()\n    sc, tc = cnt(s), cnt(t)\n    print('YES' if cmp(sc, tc) else 'NO')\n\n"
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
