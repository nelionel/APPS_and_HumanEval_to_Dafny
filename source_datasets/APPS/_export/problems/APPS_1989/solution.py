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
        _SRC = "INF = 10 ** 10\ndef merge(l, r):\n    res = l + r\n    \n    i = j = k = 0\n    while i < len(l) and j < len(r):\n        if l[i] < r[j]:\n            res[k] = l[i]\n            k += 1\n            i += 1\n        else:\n            res[k] = r[j]\n            k += 1\n            j += 1\n    while i < len(l):\n        res[k] = l[i]\n        k += 1\n        i += 1\n    while j < len(r):\n        res[k] = r[j]\n        k += 1\n        j += 1\n\n    return res\n\ndef solve(fl, fr, l, r):\n    if l == r:\n        return 0\n    \n    mid = (l + r) // 2\n    res = solve(fl, fr, l, mid) + solve(fl, fr, mid + 1, r)\n\n    i, j = l, mid + 1\n    while i <= mid:\n        while j <= r and fr[j] < fl[i]:\n            j += 1\n        res += j - mid - 1\n        i += 1\n    fl[l: r + 1] = merge(fl[l: mid + 1], fl[mid + 1: r + 1])\n    fr[l: r + 1] = merge(fr[l: mid + 1], fr[mid + 1: r + 1])\n    return res\n\ndef __starting_point():\n    n = int(input())\n    a = list(map(int, input().split()))\n\n    fl, cnt = [], {}\n    for x in a:\n        cnt[x] = cnt.get(x, 0) + 1\n        fl.append(cnt[x])\n\n    fr, cnt = [], {}\n    for x in a[::-1]:\n        cnt[x] = cnt.get(x, 0) + 1\n        fr.append(cnt[x])\n    fr = fr[::-1]\n\n#     print(fl, fr)\n    print(solve(fl, fr, 0, n - 1))\n#     print(fl, fr)\n\n__starting_point()"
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
