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
        _SRC = "H, n = list(map(int, input().split()))\nd = list(map(int, input().split()))\n\nt = 0\nmiPt = H\nfor a in d:\n  t += 1\n  H += a\n  miPt = min(miPt, H)\n  if H <= 0:\n    print(t)\n    return\n\nif sum(d) >= 0:\n  print(-1)\n  return\n\njump = max(0, miPt // -sum(d) - 2)\nH -= jump * -sum(d)\nt += n * jump\nfor i in range(100000000000000000):\n  t += 1\n  H += d[i % n]\n  if H <= 0:\n    print(t)\n    return\n"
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
