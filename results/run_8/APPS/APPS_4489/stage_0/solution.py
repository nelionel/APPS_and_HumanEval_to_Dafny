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
        _SRC = "def resolve():\n    n = int(input())\n    blue_cards = list()\n    for i in range(n):\n        card = input()\n        blue_cards.append(card)\n    blue_cards = sorted(blue_cards)\n    m = int(input())\n    red_cards = list()\n    for i in range(m):\n        card = input()\n        red_cards.append(card)\n    red_cards = sorted(red_cards)\n    former = \"\"\n    cards_points = []\n    for card in blue_cards:\n        point = 0\n        if former == card:\n            continue\n        else:\n            p = blue_cards.count(card)\n            m = red_cards.count(card)\n            point = p - m\n            cards_points.append(point)\n            former = card\n    cards_points = sorted(cards_points)\n    if cards_points[-1] < 0:\n        print(0)\n    else:\n        print(cards_points[-1])\nresolve()"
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
