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
        _SRC = "from itertools import permutations\n\ntab = []\n\nfor i in range(5):\n  buf = input().split(\" \")\n  X = []\n  for j in range(5):\n    X.append(int(buf[j]))\n  tab.append(X)\n\nres = 0\n\nfor perm in permutations([0,1,2,3,4], 5):\n  wyn = 0\n  wyn += tab[perm[0]][perm[1]]\n  wyn += tab[perm[1]][perm[0]]\n  wyn += tab[perm[2]][perm[3]]\n  wyn += tab[perm[3]][perm[2]]\n  \n  wyn += tab[perm[1]][perm[2]]\n  wyn += tab[perm[3]][perm[4]]\n  wyn += tab[perm[2]][perm[1]]\n  wyn += tab[perm[4]][perm[3]]\n  \n  wyn += tab[perm[2]][perm[3]]\n  wyn += tab[perm[3]][perm[2]]\n  \n  wyn += tab[perm[3]][perm[4]]\n  wyn += tab[perm[4]][perm[3]]\n  \n  res = max(wyn, res)\n  \nprint(res)"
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
