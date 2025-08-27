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
        _SRC = "n, d = map(int, input().split())\nline = list(map(int, input().split()))\npref = [0] * n\nmaxx = 0\nfor i in range(n):\n    pref[i] = pref[max(i - 1, 0)] + line[i]\n    maxx = max(maxx, pref[i])\nmaxr = [0] * n\nfor i in range(n - 1, -1, -1):\n    if i == n - 1:\n        maxr[i] = pref[i]\n    else:\n        maxr[i] = max(maxr[i + 1], pref[i])\nsm = 0\nbon = 0\nans = 0\nb = True\nif maxx > d:\n    b = False\nfor i in range(n):\n    elem = line[i]\n    sm += elem\n    if elem == 0:\n        #print(sm, bon)\n        if sm + bon < 0:\n            ans += 1\n            bon += max(0, d - (maxr[i] + bon))\n        if sm + bon < 0:\n            b = False\n            break\n    if sm + bon > d:\n        b = False\n        break\nif b == False:\n    print(-1)\nelse:\n    print(ans)"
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
