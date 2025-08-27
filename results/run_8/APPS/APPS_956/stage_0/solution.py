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
        _SRC = "m, k = [int(x) for x in input().split()]\n\nseen = 0\nusers = set()\nfriendsof = {}\nfor i in range(m):\n\ta, b = [int(x) for x in input().split()]\n\tusers.add(a)\n\tusers.add(b)\n\tif a in friendsof:\n\t\tfriendsof[a].add(b)\n\telse:\n\t\tfriendsof[a] = set((b,))\n\tif b in friendsof:\n\t\tfriendsof[b].add(a)\n\telse:\n\t\tfriendsof[b] = set((a,))\n\nusers_sorted = list(users)\nusers_sorted.sort()\n\nfor u in users_sorted:\n\tpossible = []\n\tthis_friends = friendsof[u]\n\t\n\tfor v in users_sorted:\n\t\tif v in this_friends: continue\n\t\tif v == u: continue\n\t\tcommon = friendsof[v].intersection(this_friends)\n\t\t\n\t\tif len(common) * 100 >= k * len(this_friends):\n\t\t\tpossible.append(v)\n\t\n\tprint('{}:'.format(u), len(possible), *possible)"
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
