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
        _SRC = "import bisect\nfrom functools import lru_cache\n\ng, d, f = tuple(map(int, input().split()))\n\ngoals = list(map(int, input().split()))\ndefs = list(map(int, input().split()))\nforwards = list(map(int, input().split()))\n\ngoals.sort()\ndefs.sort()\nforwards.sort()\n\nforwards.append(100000000)\ndefs.append(100000000)\ngoals.append(100000000)\n\nnumers = []\nroles = []\ngi, di, fi = 0, 0, 0\n\nfor i in range(d + g + f):\n    numers.append(min(goals[gi], defs[di], forwards[fi]))\n\n    if numers[-1] == goals[gi]:\n        roles.append(1)\n        gi += 1\n\n    if numers[-1] == forwards[fi]:\n        roles.append(3)\n        fi += 1\n\n    if numers[-1] == defs[di]:\n        roles.append(2)\n        di += 1\n\n#print(numers)\n#print(roles)\n\n\n@lru_cache()\ndef my_comb(n, k):\n    if k == 0:\n        return 1\n    if n < k:\n        return 0\n    if n == k:\n        return 1\n    if k == 3:\n        return (n * (n - 1) * (n - 2)) // 6\n    if k == 2:\n        return (n * (n - 1)) // 2\n    if k == 1:\n        return n\n    assert False\n\n\ndef solve(numers, roles):\n    ans = 0\n    for i in range(len(numers)):\n        # check all combinations with guy i\n\n        possible_max_num = bisect.bisect_right(numers, numers[i] * 2)\n\n        if possible_max_num - i < 5:\n            continue\n\n        avaliable_f = roles[i + 1: possible_max_num].count(3)\n        avaliable_d = roles[i + 1: possible_max_num].count(2)\n        avaliable_g = roles[i + 1: possible_max_num].count(1)\n\n        needed_f, needed_d, needed_g = 3, 2, 1\n\n        if roles[i] == 1:\n            needed_g -= 1\n        elif roles[i] == 2:\n            needed_d -= 1\n        else:\n            needed_f -= 1\n\n        possible_combinations_with_ith = my_comb(avaliable_d, needed_d) * my_comb(avaliable_f, needed_f) * my_comb(\n            avaliable_g, needed_g)\n        ans += possible_combinations_with_ith\n\n    return ans\n\n\nprint(solve(numers, roles))\n"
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
