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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n    n = int(input())\n    lims = [tuple(int(v) for v in input().split()) for _ in range(n)]\n    ctime = 0\n    ans = []\n    for l, r in lims:\n        if l >= ctime:\n            ans.append(l)\n            ctime = l + 1\n        elif r < ctime:\n            ans.append(0)\n        else:\n            ans.append(ctime)\n            ctime += 1\n    print(' '.join(str(v) for v in ans))\n"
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
