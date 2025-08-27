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
        _SRC = "n, k, p = [int(c) for c in input().split()]\na = [int(c) for c in input().split()]\n\nnech= []\nch = []\n\nfor i in range(len(a)):\n    if a[i] % 2 == 0:\n        ch.append(a[i])\n    else:\n        nech.append(a[i])\n\nneeded_nech = k - p\n\nfree_nech = len(nech) - needed_nech\nav_ch = len(ch) + (free_nech // 2)\n\nsets = []\n\n\nif free_nech < 0 or free_nech % 2 != 0 or av_ch < p:\n    print('NO')\nelse:\n    print('YES')\n    while needed_nech > 0:\n        sets.append([nech.pop()])\n        needed_nech -= 1\n\n    while p > 0:\n        if len(ch) > 0:\n            sets.append([ch.pop()])\n        else:\n            sets.append([nech.pop(), nech.pop()])\n        p -= 1\n\n    sets[0] = sets[0] + nech + ch\n\nfor i in range(len(sets)):\n    print(len(sets[i]),' '.join(map(str,sets[i])))"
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
