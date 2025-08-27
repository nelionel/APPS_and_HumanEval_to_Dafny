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
        _SRC = "f = lambda: map(int, input().split())\nn, m = f()\nt = list(f())\nd = {i: j for j, i in enumerate(sorted(set(t)))}\nt = [d[i] for i in t]\nk = len(d)\na = [0] * k\nif m < 2 * k:\n    for j in t * m:\n        a[j] += 1\n        q = a[j]\n        j += 1\n        while j < k and a[j] < q:\n            a[j] += 1\n            j += 1\n    print(a[-1])\n    return\na = [0] * k\nfor j in t * k:\n    a[j] += 1\n    q = a[j]\n    j += 1\n    while j < k and a[j] < q:\n        a[j] += 1\n        j += 1\nb = [0] * k\nt.reverse()\nfor j in t * k:\n    b[j] += 1\n    q = b[j]\n    j -= 1\n    while j > -1 and b[j] < q:\n        b[j] += 1\n        j -= 1\nprint(max(a[j] + (m - 2 * k) * t.count(j) + b[j] for j in range(k)))"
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
