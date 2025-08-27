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
        _SRC = "3\n\nimport math\n\nn = int(input())\npoints = [tuple(map(int, input().split())) for _ in range(n)]\nangles = sorted([math.atan2(x, y) for x, y in points])\nangles.append(angles[0] + 2 * math.pi)\nmax_angle = max([abs(a - b) for a, b in zip(angles[:-1], angles[1:])] + [])\nprint('%0.9f' % (180 * (2 * math.pi - max_angle) / math.pi))\n"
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
