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
        _SRC = "import sys\nit = iter(sys.stdin.readlines())\ninput = it.__next__\nn, k = list(map(int, input().split()))\nd, c = [0] * n, [0] * n\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    d[i], c[i] = a, k - b\n\np, r, pre, suf, sm, mx = list(range(n)), [0] * n, c[:], c[:], c[:], c[:]\n\ndef find(x):\n    if x != p[x]:\n        p[x] = find(p[x])\n    return p[x]\n\ndef union(x, y, w):\n    x, y = find(x), find(y)\n    z = y if r[y] > r[x] else x\n    r[x] += r[x] == r[y]\n    mx[z] = max(mx[x], mx[y], suf[x] + pre[y])\n    pre[z] = max(pre[x], sm[x] + pre[y])\n    suf[z] = max(suf[x] + sm[y], suf[y])\n    sm[z] = sm[x] + sm[y]\n    p[x] = p[y] = z\n    return mx[z] - w ** 2\n\nans = max(0, max(c))\nfor w, i in sorted((d[i + 1] - d[i], i) for i in range(n - 1)):\n    ans = max(ans, union(i, i + 1, w))\nprint(ans)\n"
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
