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
        _SRC = "from collections import defaultdict\nn, m = list(map(int, input().split()))\ndata = defaultdict(dict)\n\nfor _ in range(n):\n    name, region, score = input().split()\n    region = int(region)\n    score = int(score)\n    if region not in data:\n        data[region] = defaultdict(list)\n\n    data[region][score].append(name)\n\nfor r in range(1, m + 1):\n    scores = data[r]\n    score_list = list(scores)\n    score_list.sort()\n    best = score_list[-1]\n    if len(scores[best]) > 2:\n        print('?')\n    elif len(scores[best]) == 1:\n        second = score_list[-2]\n        if len(scores[second]) >= 2:\n            print('?')\n        else:\n            name1 = scores[best][0]\n            name2 = scores[second][0]\n            print(name1, name2)\n    else:\n        print(' '.join(scores[best]))\n"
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
