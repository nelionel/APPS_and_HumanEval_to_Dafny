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
        _SRC = "n = int(input())\na = []\nfor i in range(n):\n\th, m = map(int, input().split(\":\"))\n\ta.append((h + 24) * 60 + m)\n\ta.append(h * 60  + m)\na.sort()\nj = 0\ns = 0\nans = 0\nfor i in range(0, 48 * 60):\n\tif (j < 2 * n and a[j] == i):\n\t\tans = max(ans, s)\n\t\ts = 0\n\t\tj += 1\n\t\tcontinue\n\telse:\n\t\ts += 1\nh = ans // 60\nm = ans % 60\nhans = \"\"\nmans = \"\"\nif h < 10:\n\thans = \"0\" + str(h)\nelse:\n\thans = str(h)\nif m < 10:\n\tmans = \"0\" + str(m)\nelse:\n\tmans = str(m)\nprint(hans + \":\" + mans)"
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
