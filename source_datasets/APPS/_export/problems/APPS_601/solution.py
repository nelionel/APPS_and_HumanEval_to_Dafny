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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n    p, f = [int(x) for x in input().split()]\n    cs, cw = [int(x) for x in input().split()]\n    s, w = [int(x) for x in input().split()]\n    if s > w:\n        s, w = w, s\n        cs, cw = cw, cs\n\n    best = 0\n    for i in range(cs + 1):\n        if s*i <= p:\n            war_me = min((p - s*i)//w, cw)\n            tb = i + war_me\n            sword_him = min(cs - i, f//s)\n            tb += sword_him\n            war_him = min((f - s*sword_him)//w, cw - war_me)\n            tb += war_him\n            best = max(best, tb)\n    print(best)\n\n"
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
