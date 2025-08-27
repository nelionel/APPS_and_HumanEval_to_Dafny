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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nclass Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\ndef get(x0, a, n):\n    r = 0\n    for i in range(n):\n        p = (x0 - a[i].x)*(x0 - a[i].x) + 1.0*a[i].y*a[i].y\n        p = p/2.0/a[i].y\n        if p < 0:\n            p = -p\n        r = max(r, p)\n    return r\n\ndef main():\n    n = int(input())\n    pos, neg = False, False\n    a = []\n    for i in range(n):\n        x, y = map(int, input().split())\n        t = Point(x, y)\n        if t.y > 0:\n            pos = True\n        else:\n            neg = True\n        a.append(t)\n    if pos and neg:\n        return -1\n    if neg:\n        for i in range(n):\n            a[i].y = -a[i].y\n    L, R = -1e8, 1e8\n    for i in range(120):\n        x1 = L + (R-L)/3\n        x2 = R - (R-L)/3\n        if get(x1, a, n) < get(x2, a, n):\n            R = x2\n        else:\n            L = x1\n    return get(L, a, n)\n\ndef __starting_point():\n    print(main())\n__starting_point()"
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
