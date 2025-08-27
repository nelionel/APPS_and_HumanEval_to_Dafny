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
        _SRC = "s = input()\nlast = s.rfind('#')\ndif = s.count('(')-s.count(')')-s.count('#')\ntry:\n    assert dif >= 0\n    lev = 0\n    out = []\n    for i in range(len(s)):\n        c = s[i]\n        if c == '(': lev += 1\n        elif c == ')':\n            lev -= 1\n            assert lev >= 0\n        elif c == '#':\n            lev -= 1\n            if i == last:\n                out.append(dif+1)\n                lev -= dif\n            else:\n                out.append(1)\n            assert lev >= 0\n    assert lev == 0\n    for x in out: print(x)\nexcept AssertionError:\n    print(-1)\n    \n"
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
