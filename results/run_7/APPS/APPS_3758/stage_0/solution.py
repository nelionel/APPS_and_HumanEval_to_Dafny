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
        _SRC = "import bisect\n\nn = int(input())\ns = input()\npackmans = []\nstars = []\nfor i in range(n):\n    if s[i] == '*':\n        stars.append(i)\n    elif s[i] == 'P':\n        packmans.append(i)\n\nif len(stars) == 0:\n    print(0)\n    return\n\n\ndef check(t):\n    first_to_eat = 0\n    for i in range(len(packmans)):\n        x = stars[first_to_eat]\n        if packmans[i] > x:\n            if packmans[i] - x > t:\n                return False\n            d1 = t - 2 * (packmans[i] - x)\n            d2 = (t - (packmans[i] - x)) // 2\n            first_to_eat = bisect.bisect_right(stars, packmans[i] + max(d1, d2))\n            if first_to_eat < len(stars) and stars[first_to_eat] == packmans[i] + max(d1, d2):\n                first_to_eat += 1\n\n        else:\n            j = bisect.bisect_right(stars, packmans[i] + t)\n            if first_to_eat < len(stars) and stars[first_to_eat] == packmans[i] + t:\n                first_to_eat += 1\n            first_to_eat = max(j, first_to_eat)\n        if first_to_eat >= len(stars):\n            return True\n    return first_to_eat >= len(stars)\n\n\nl = 0\nr = 2 * n + 1\n\nwhile r - l > 1:\n    m = (l + r) // 2\n    if check(m):\n        r = m\n    else:\n        l = m\nprint(r)\n"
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
