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
        _SRC = "#CF Round 150. Div II Prob. A - Dividing Orange\nimport sys\n\nIn = sys.stdin\nn, k = [int(x) for x in In.readline().split()]\narr, s, cnt = [int(x) for x in In.readline().split()], set(), 1;\ns.update(arr)\nfor i in range(k):\n    c = [arr[i]]\n    for j in range(n - 1):\n        while (cnt in s):\n            cnt += 1;\n        c.append(cnt)\n        cnt += 1;\n    sep = ' '\n    print (sep.join(map(str, c)))"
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
