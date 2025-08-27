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
        _SRC = "import sys\nimport math\n\n\na, b, n = list(map(int, str.split(sys.stdin.readline())))\ns = lambda i: a + (i - 1) * b\nS = lambda i: a * i + b * i * (i - 1) // 2\nfor _ in range(n):\n\n    l, t, m = list(map(int, str.split(sys.stdin.readline())))\n    # Si = a * r + b * r * (r - 1) / 2\n    # Si = b / 2 * r ^ 2 - (b / 2 - a) * r\n    # si = a + (i - 1) * b => (si - a) / b + 1 = i\n\n    # (S(r) - S(l-1)) / t <= m\n    # S(r) <= m * t + S(l-1)\n    # b / 2 * r ^ 2 - (b / 2 - a) * r - m * t - S(l-1) <= 0\n    # D = (b / 2 - a) ^ 2 + 4 * b / 2 * (m * t + S(l-1))\n    d = (b / 2 - a) ** 2 + 4 * b / 2 * (m * t + S(l - 1))\n    if d < 0:\n\n        print(-1)\n        continue\n\n    r = min(\n        math.floor((t - a) / b + 1),\n        math.floor(((b / 2 - a) + math.sqrt(d)) / b)\n    )\n    if r < l:\n\n        print(-1)\n\n    else:\n\n        print(r)\n"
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
