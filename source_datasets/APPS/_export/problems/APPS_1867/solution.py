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
        _SRC = "import collections\n\nn = int(input())\nAs = list(map(int, input().split()))\n\ndef solve(n, As):\n    counter = collections.Counter(As)\n    candidates = []\n    prev_freq = 0\n    for num, freq in counter.most_common():\n        if prev_freq and prev_freq!= freq:\n            break\n        candidates.append(num)\n        prev_freq = freq\n    lr = {cand:[] for cand in candidates}\n    for i, a in enumerate(As, 1):\n        if a in lr:\n            lr[a].append(i)\n    minspan = float('inf')\n    for pos in list(lr.values()):\n        if pos[-1] - pos[0] < minspan:\n            minspan = pos[-1] - pos[0]\n            LR = (pos[0], pos[-1])\n    return LR\n\nprint(*solve(n, As))\n"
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
