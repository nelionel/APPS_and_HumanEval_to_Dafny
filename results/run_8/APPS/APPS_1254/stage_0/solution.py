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
        _SRC = "\nnum_students, num_cats = [int(x) for x in input().split()]\n\ncats = [[] for _ in range(num_cats)]\n\nfor _ in range(num_students):\n    cat_idx, skill = [int(x) for x in input().split()]\n    cat_idx -= 1\n    cats[cat_idx].append(skill)\n\nfor cat in cats:\n    cat.sort(key=lambda x : -x)\n\nentries = []\n\nfor cat in cats:\n    team_size = 0\n    team_skill = 0\n    for skill in cat:\n        team_size += 1\n        team_skill += skill\n        entries.append((team_size, -team_skill))\n\nentries.sort()\n\nbest_skill = 0\ntotal_skill = 0\ncurr_size = 1\nfor entry in entries:\n    size, neg_skill = entry\n    skill = -neg_skill\n\n    if size != curr_size:\n        best_skill = max(total_skill, best_skill)\n        curr_size = size\n        total_skill = 0\n\n    if skill > 0:\n        total_skill += skill\n\nbest_skill = max(total_skill, best_skill)\n\nprint(best_skill)\n"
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
