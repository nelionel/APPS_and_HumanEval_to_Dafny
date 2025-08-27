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
        _SRC = "#!/usr/bin/env python3\ndef solve():\n    n, k = list(map(int, input().split()))\n    temps = list(map(int, input().split()))\n\n    summer_seqs = []\n    winter_seqs = []\n\n    cur_season = 1\n    cur_len = 0\n    for t in temps:\n        # print(\"Handling\", t)\n        if cur_season * t > 0 or (t == 0 and cur_season == 1):\n            cur_len += 1\n            # print(\"Adding...\")\n        else:\n            # print(\"Thats new!\")\n            if cur_season == 1:\n                summer_seqs.append(cur_len)\n            else:\n                winter_seqs.append(cur_len)\n            cur_len = 1\n            cur_season = -cur_season\n    if cur_season == 1:\n        summer_seqs.append(cur_len)\n    else:\n        winter_seqs.append(cur_len)\n\n    summer_seqs = summer_seqs[1:]\n\n    cur_len = sum(winter_seqs)\n\n    if cur_len > k:\n        return -1\n\n    if len(summer_seqs) == 0:\n        return 1 if len(winter_seqs) != 0 else 0\n\n    changes = len(summer_seqs) + len(winter_seqs)\n\n    last_sum_seq = None\n    if temps[-1] >= 0:\n        last_sum_seq = summer_seqs[-1]\n        summer_seqs = summer_seqs[:-1]\n\n    summer_seqs = list(sorted(summer_seqs))\n\n    # print(\"Changes needed so far:\", changes)\n    # print(\"Summer seqs: \", len(summer_seqs))\n    # print(\"Last summer seq:\", last_sum_seq)\n    # print(\"Can drive for another\", k - cur_len)\n\n    for s in summer_seqs:\n        if k - cur_len >= s:\n            changes -= 2\n            cur_len += s\n        else:\n            break\n\n    # print(\"Before last summer we can drive for\",\n    #       k - cur_len, \"having \", changes, \"changes\")\n\n    if last_sum_seq is not None:\n        if k - cur_len >= last_sum_seq:\n            # print(\"and dont change at last\")\n            changes -= 1\n\n    return changes\n\n\ndef __starting_point():\n    print(solve())\n\n__starting_point()"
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
