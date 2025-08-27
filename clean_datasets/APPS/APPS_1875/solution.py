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
        _SRC = "# calculate convex of polygon v.\n# v is list of complexes stand for points.\ndef convex(v, eps=1e-8):\n\n    # fetch the seed point\n    v.sort(key=lambda x:(x.real,x.imag))\n    v = v[0:1] + sorted(v[1:], key=lambda x:(x-v[0]).imag/abs(x-v[0]))\n\n    n = 1\n    for i in range(2, len(v)):\n        while n > 1 and ((v[n]-v[n-1])*(v[i]-v[n]).conjugate()).imag>-eps:\n            n -= 1\n        else:\n            n += 1\n            v[n] = v[i]\n\n    v[n+1:] = []\n\n    return v\n\n# calculate the area of a polygon v, anti-clockwise.\n# v is list of complexes stand for points.\ndef area(v):\n    ans = 0\n    for i in range(2, len(v)):\n        ans += ((v[i]-v[i-1])*(v[i-1]-v[0]).conjugate()).imag\n    return ans * 0.5\n\nn = int(input())\nv = [complex(*tuple(map(int, input().split()))) for i in range(0, n)]\n\nw = convex(v)\nn = len(w)\n\nans = 0\n\ndef tri(i, j, k): return abs(((w[i]-w[j])*(w[i]-w[k]).conjugate()).imag) * 0.5\n\nfor i in range(0, n):\n    \n    for j in range(i+2, n):\n\n        if i == 0 and j == n-1: continue\n        \n        l = i + 1\n        r = j\n        while l < r-1:\n            k = l+r>>1\n            if tri(i, j, k) > tri(i, j, k-1):\n                l = k\n            else:\n                r = k\n                \n        s1 = tri(i, j, l)\n\n        l = j - n + 1\n        r = i\n        while l < r-1:\n            k = l+r>>1\n            if tri(i, j, k) > tri(i, j, k-1):\n                l = k\n            else:\n                r = k\n        \n        s2 = tri(i, j, l)\n\n        ans = max(ans, s1 + s2)\n\nif n == 3:\n    for p in v:\n        if not p in w:\n            w.append(p)\n            ans = max(ans, area(w))\n            w.pop()\n        \nprint(ans)\n"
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
