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
        _SRC = "for __ in range(int(input())):\n    a = list(map(int, input()))\n    ar1 = []\n    ar2 = []\n    for elem in a:\n        if elem % 2 == 0:\n            ar1.append(elem)\n        else:\n            ar2.append(elem)\n    ans = []\n    i = 0\n    j = 0\n    while i < len(ar1) and j < len(ar2):\n        if ar1[i] < ar2[j]:\n            ans.append(ar1[i])\n            i += 1\n        else:\n            ans.append(ar2[j])\n            j += 1\n    if i < len(ar1):\n        for h in range(i, len(ar1)):\n            ans.append(ar1[h])\n    if j < len(ar2):\n        for h in range(j, len(ar2)):\n            ans.append(ar2[h])\n    print(''.join(map(str, ans)))"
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
