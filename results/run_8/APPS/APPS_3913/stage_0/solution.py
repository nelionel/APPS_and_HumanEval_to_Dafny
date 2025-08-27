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
        _SRC = "N = int(input())\np = input()\nM = int(input())\nwords = [input() for _ in range(M)]\ncnt = 0\nletters = [set() for _ in range(M)]\nused = set()\nfor c in p:\n    used.add(c)\nfail = [False]*M\n\nfor i, w in enumerate(words):\n    for j, c in enumerate(w):\n        if p[j] == '*':\n            letters[i].add(c)\n            if c in used:\n                fail[i] = True\n        elif p[j] != c:\n            fail[i] = True\n\nfor i in range(26):\n    ch = chr(ord('a') + i)\n    ok = True\n    for i, s in enumerate(letters):\n        ok = ok and (ch in s or fail[i])\n    if ok: cnt += 1\nprint(cnt)\n"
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
