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
        _SRC = "import sys\nn = 500001\nsqrt = int(0.75 * n**0.5)\n\ndata = [0]*(n)\nans = [[]]\nout = []\nfor i in range(1, sqrt):\n    ans.append([0]*i)\nj = int(sys.stdin.readline())\nqus = sys.stdin.readlines()\nfor qu in qus:\n    q = [int(i) for i in qu.split()]\n    if q[0] == 1:\n        x = q[1]\n        y = q[2]\n        data[x] += y\n        for i in range(1, sqrt):\n            ans[i][x%i] += y\n    else:\n        if q[1] < sqrt:\n            out.append(str(ans[q[1]][q[2]]))\n        else:\n            out.append(str(sum([data[i] for i in range(q[2], n, q[1])])))\n            \nsys.stdout.write('\\n'.join(out) + '\\n')"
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
