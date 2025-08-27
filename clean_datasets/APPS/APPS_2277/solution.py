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
        _SRC = "import sys\n\n#f = open('input', 'r')\nf = sys.stdin\nn = int(f.readline())\na = list(map(int, f.readline().split()))\n\ncnt = 0\nfor i in range(n):\n  cnt += sum([1 for x in a[i+1:] if x < a[i]])\n\nm = int(f.readline())\nfor _ in range(m):\n  l, r = list(map(int, f.readline().split()))\n  c = r-l\n  cnt += (c*(c+1)//2)%2\n  if cnt%2 == 0:\n    print('even')\n  else:\n    print('odd')\n"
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
