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
        _SRC = "from collections import *\nimport sys\ntry: inp = raw_input\nexcept: inp = input\ndef err(s):\n    sys.stderr.write('{}\\n'.format(s))\n\ndef ni():\n    return int(inp())\n\ndef nl():\n    return [int(_) for _ in inp().split()]\n\n\ndef solve():\n    n, L, R = nl()\n    L -= 1\n    R -= 1\n    SM = 0\n    out = []\n    for i in range(1, n):\n        no = (n - i)*2\n        if no + SM <= L:\n            SM += no\n            continue\n        if SM > R: continue\n        ARR = [i if j%2 == 0 else i + j//2 + 1 for j in range(no)]\n        start = max(0, L - SM)\n        end = R - SM + 1\n        out.extend(ARR[start:end])\n        SM += no\n    if R == SM:\n        out.append(1)\n    print(' '.join(map(str, out)))\n\n\n\n\n\nT = ni()\nfor _ in range(T):\n    solve()\n"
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
