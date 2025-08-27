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
        _SRC = "import sys\n\n\ndef count(n, k, field):\n    blank = 0\n    cnt = [[0] * (n - k + 1) for _ in range(n)]\n    for i, row in enumerate(field):\n        l = row.find('B')\n        r = row.rfind('B')\n        if l == r == -1:\n            blank += 1\n            continue\n        if r - l + 1 > k:\n            continue\n        kl = max(0, r - k + 1)\n        kr = min(l + 1, n - k + 1)\n        cnt[i][kl:kr] = [1] * (kr - kl)\n\n    acc = [[0] * (n - k + 1) for _ in range(n - k + 1)]\n    t_cnt = list(zip(*cnt))\n    for i, col in enumerate(t_cnt):\n        aci = acc[i]\n        tmp = sum(col[n - k:])\n        aci[n - k] = tmp\n        for j in range(n - k - 1, -1, -1):\n            tmp += col[j]\n            tmp -= col[j + k]\n            aci[j] = tmp\n\n    return blank, acc\n\n\nn, k = list(map(int, input().split()))\nfield = [line.strip() for line in sys.stdin]\nbh, hor = count(n, k, field)\nt_field = [''.join(col) for col in zip(*field)]\nbv, t_var = count(n, k, t_field)\nvar = list(zip(*t_var))\n\nprint(bh + bv + max(h + v for (rh, rv) in zip(hor, var) for (h, v) in zip(rh, rv)))\n"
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
