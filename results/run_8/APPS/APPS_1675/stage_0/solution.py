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
        _SRC = "def main():\n    n = int(input())\n    teams = [input().split() for _ in range(n)]\n    ans = [list((0, 0)) for _ in range(n)]\n    home = dict()\n\n    for i in range(n):\n        home[teams[i][0]] = home.get(teams[i][0], 0) + 1\n\n    for i in range(n):\n        ans[i][0] = n - 1 + home.get(teams[i][1], 0)\n        ans[i][1] = n - 1 - home.get(teams[i][1], 0)\n\n    for i in range(n):\n        ans[i] = '{} {}'.format(ans[i][0], ans[i][1])\n\n    print('\\n'.join(ans))\n\ndef __starting_point():\n    main()\n__starting_point()"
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
