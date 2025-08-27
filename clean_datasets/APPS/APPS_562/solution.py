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
        _SRC = "n = int(input())\nshows = []\nfor i in range(n):\n  l, r = map(int, input().split())\n  shows.append((l,r))\n  \nshows.sort()\n\na_endtime, b_endtime = -1, -1\nfor show in shows:\n  if show[0] <= a_endtime:\n    print('NO')\n    break\n  else:\n    a_endtime = show[1]\n    if a_endtime > b_endtime:\n      a_endtime, b_endtime = b_endtime, a_endtime\n  \nelse:\n  print('YES')"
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
