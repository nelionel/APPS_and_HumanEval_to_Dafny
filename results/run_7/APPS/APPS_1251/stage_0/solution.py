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
        _SRC = "import sys\nsys.setrecursionlimit(10000)\n\ns, n = 1, int(input())\nt = [(q, i) for i, q in enumerate(map(int, input().split()))]\n\ne = (2e9, 0)\nwhile s < n: s <<= 1\nh = [e] * s + t + [e] * (s - n)\n\nk = s - 1\nwhile k:\n    j = k << 1\n    h[k] = min(h[j], h[j + 1])\n    k -= 1\n\ndef f(a, l, r):\n    if r - l < 1: return 0\n    if r - l < 2: return int(t[l][0] != a)\n    p, q = [(s, l, r)], e\n    while p:\n        k, u, v = p.pop()\n        if u < v:\n            if u & 1:\n                q = min(q, h[k + u])\n                u += 1\n            if v & 1:\n                q = min(q, h[k + v - 1])\n            p.append((k >> 1, u >> 1, v >> 1))\n    b, m = q\n    d, n = b - a, r - l\n    return min(n, d + f(b, l, m) + f(b, m + 1, r)) if d < n else n\n\nprint(f(0, 0, n))"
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
