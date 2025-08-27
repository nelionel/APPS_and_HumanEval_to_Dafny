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
        _SRC = "# python3\nfrom sys import stdin\nfrom collections import namedtuple\n\n\ndef readline(): return tuple(map(int, input().split()))\n\n\nn, a, b = readline()\nhand = [tuple(map(int, line.split())) for line in stdin.readlines()]\n\nif not b:\n    print(sum(creature[1] for creature in hand))\nelse:\n    hand.sort(key=lambda self: self[0] - self[1])\n\n    best = 0\n    if n > b:\n        l = hand[n - b]\n        lost = max(0, l[0] - l[1])\n        for creature in hand[:n-b]:\n            best = max(best, (creature[0] << a) - creature[1] - lost)\n\n    for creature in hand[max(0,n-b):]:\n        best = max(best, (creature[0] << a) - max(creature))\n\n    print((sum(creature[1] for creature in hand)\n          + sum(max(0, creature[0] - creature[1]) for creature in hand[max(0,n-b):])\n          + best))\n"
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
