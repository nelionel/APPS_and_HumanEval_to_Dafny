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
        _SRC = "from math import sqrt\nfrom collections import Counter\n\n\ndef f(h, w, y, x):\n    return h * w * (h + w - (x + y + 1) * 2) // 2 + h * x * (x + 1) + w * y * (y + 1)\n\n\ndef check(h, w, y, x, cnt):\n    for i in range(1, y + 1):\n        for j in range(i + 1, i + x + 1):\n            cnt[j] -= 1\n        for j in range(i, i + w - x):\n            cnt[j] -= 1\n    for i in range(h - y):\n        for j in range(i + 1, i + x + 1):\n            cnt[j] -= 1\n        for j in range(i, i + w - x):\n            cnt[j] -= 1\n    if any(cnt.values()):\n        return\n    print(f'{h} {w}\\n{y+1} {int(x)+1}')\n    raise TabError\n\n\ndef getyx(h, w, tot, cnt):\n    b = (w - 1) * .5\n    c = h * (tot - h * (w * w - 2 * w * (1 - h) - 1) * .25)\n    for y in range((h + 3) // 2):\n        d = (c - h * y * (w * y - h * w + w))\n        if d >= 0:\n            x = b - sqrt(d) / h\n            if x.is_integer() and x >= 0.:\n                check(h, w, y, int(x), cnt.copy())\n\n\ndef main():\n    n, l = int(input()), list(map(int, input().split()))\n    cnt, r, R, tot = Counter(l), 1, max(l), sum(l)\n    for r in range(1, R + 1):\n        if cnt[r] < r * 4:\n            break\n    try:\n        for h in range(r * 2 - 1, int(sqrt(n)) + 1):\n            if not n % h:\n                w = n // h\n                if f(h, w, h // 2, w // 2) <= tot <= f(h, w, 0, 0):\n                    getyx(h, w, tot, cnt)\n    except TabError:\n        return\n    print(-1)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
