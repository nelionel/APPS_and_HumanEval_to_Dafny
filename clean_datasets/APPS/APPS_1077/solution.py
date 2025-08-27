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
        _SRC = "#!/usr/bin/env python3\n\nfrom collections import Counter\n\nn, m = [int(x) for x in input().split()]\na = [int(x) for x in input().split()]\n\ntgt = n // m\nb = Counter(a)\nrd = sum(b[x] for x in b if x > m)\nr = 0\n\nfor i in range(1, m+1):\n  while rd and b[i] < tgt:\n    for j in range(n):\n      if a[j] > m:\n        b[a[j]] -= 1\n        b[i] += 1\n        a[j] = i\n        rd -= 1\n        r += 1\n        break\n  while b[i] < tgt:\n    for j in range(n):\n      if b[a[j]] > tgt:\n        b[a[j]] -= 1\n        b[i] += 1\n        a[j] = i\n        r += 1\n        break\n\nprint(tgt, r)\nprint(\" \".join(str(x) for x in a))"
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
