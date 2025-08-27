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
        _SRC = "import math\nA,B,X = map(int,input().split())\ndef Price(N):\n    d = math.floor(math.log10(N))+1\n    return A*N+B*d\nif Price(1) > X:\n    Answer = 0\nelse:\n    lef = 1\n    rig = 10**9\n    for i in range(100):\n        mid = (lef+rig)//2\n        if Price(mid) <= X:\n            Answer = mid\n            lef = mid\n        else:\n            rig = mid\n    if Price(rig) <= X:\n        Answer = rig\nprint(Answer)"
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
