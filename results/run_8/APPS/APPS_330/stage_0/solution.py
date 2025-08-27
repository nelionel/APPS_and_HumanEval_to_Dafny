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
        _SRC = "import sys, math\n\n#f = open('input_0', 'r')\nf = sys.stdin\n\nP, Y = list(map(int, f.readline().split()))\n\nis_ok = False\nfor t in range(Y, P, -1):\n  is_ok = True\n  for x in range(2, P+1):\n    if t%x == 0:\n      is_ok = False\n      break\n    if x*x > t:\n      break\n  if is_ok:\n    print(t)\n    break\nif not is_ok:\n  print(-1)\n"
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
