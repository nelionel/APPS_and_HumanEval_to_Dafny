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
        _SRC = "n, k = list(map(int, input().split()))\nA = list(map(int, input().split()))\ncumsum = [0]\n\nfor a in A:\n   cumsum.append(cumsum[-1] + a)\n#print(cumsum)\npows = set([k**i for i in range(50)])\ncum = dict({})\ncum[0] = 1\n\nres = 0\n\nfor x in cumsum[1:]:\n    for pow in pows:\n        if (x - pow) in cum:\n            res += cum[x - pow]\n    if x in cum:\n        cum[x] += 1\n    else:\n        cum[x] = 1\n\nprint(res)\n"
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
