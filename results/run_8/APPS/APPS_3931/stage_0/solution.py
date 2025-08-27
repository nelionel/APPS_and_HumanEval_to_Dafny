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
        _SRC = "def main():\n  trips, reg, cheap, cards, card_cost = list(map(int, input().split()))\n\n  costs = []\n  indexes = {}\n  total = 0\n  last = \"\"\n\n  for i in range(trips):\n    a, b = input().split()\n    pair = (min(a, b), max(a, b))\n\n    if pair in indexes:\n      index = indexes[pair]\n    else:\n      costs.append(0)\n      indexes[pair] = len(costs) - 1\n      index = len(costs) - 1\n\n    total += (cheap if a == last else reg)\n    costs[index] += (cheap if a == last else reg)\n    last = b\n\n  costs = sorted(costs, reverse = True)\n\n  for c in costs:\n    if c < card_cost or cards <= 0:\n      break\n    total -= c\n    total += card_cost\n    cards -= 1\n\n  print(total)\n\nmain()\n"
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
