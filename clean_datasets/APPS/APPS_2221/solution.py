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
        _SRC = "x1, y1 = map(int, input().split())\nx2, y2 = map(int, input().split())\nn = int(input())\ns = input()\npsx = [0 for i in range(n)]\npsy = [0 for i in range(n)]\n\nif s[0] == 'L':\n    psx[0] = -1\nelif s[0] == 'R':\n    psx[0] = +1\n\nif s[0] == 'D':\n    psy[0] = -1\nelif s[0] == 'U':\n    psy[0] = +1\n\nfor i in range(1, n):\n    psx[i] = psx[i-1]\n    psy[i] = psy[i-1]\n    \n    if s[i] == 'L':\n        psx[i] += -1\n    elif s[i] == 'R':\n        psx[i] += +1\n    \n    if s[i] == 'D':\n        psy[i] += -1\n    elif s[i] == 'U':\n        psy[i] += +1\n\ndef valid(step):\n    cycle = step // n\n    rem = step % n\n    x = x1\n    y = y1\n    x += psx[n-1] * cycle\n    y += psy[n-1] * cycle\n    if rem > 0:\n        x += psx[rem-1]\n        y += psy[rem-1]\n    ManhattanDistance = abs(x - x2) + abs(y - y2)\n    return (ManhattanDistance <= step)\n    \ndef binsearch(top, bot):\n    res = -1\n    while top <= bot:\n        mid = (top + bot) // 2\n        if valid(mid):\n            res = mid\n            bot = mid - 1\n        else:\n            top = mid + 1\n    return res\n    \n\nprint(binsearch(0, 1000000000000000000))"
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
