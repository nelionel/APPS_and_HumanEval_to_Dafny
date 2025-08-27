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
        _SRC = "def ziped(a):\n\tp = []\n\tfor i in a:\n\t\tx = int(i.split('-')[0])\n\t\ty = i.split('-')[1]\n\t\tif len(p) > 0 and p[-1][1] == y:\n\t\t\tp[-1][0] += x\n\t\telse:\n\t\t\tp.append([x, y])\n\treturn p\n\ndef solve(a, b , c):\n\tans = 0\n\tif len(b) == 1:\n\t\tfor token in a:\n\t\t\tif c(token, b[0]):\n\t\t\t\tans += token[0] - b[0][0] + 1\n\t\treturn ans\n\t\t\n\tif len(b) == 2:\n\t\tfor i in range(len(a) - 1):\n\t\t\tif c(a[i], b[0]) and c(a[i + 1], b[-1]):\n\t\t\t\tans += 1\n\t\treturn ans\n\t\t\n\tv = b[1 : -1] + [[100500, '#']] + a\n\tp = [0] * len(v)\n\tfor i in range(1, len(v)):\n\t\tj = p[i - 1]\n\t\twhile j > 0 and v[i] != v[j]:\n\t\t\tj = p[j - 1]\n\t\tif v[i] == v[j]:\n\t\t\tj += 1\n\t\tp[i] = j\n\t\t\n\tfor i in range(len(v) - 1):\n\t\tif p[i] == len(b) - 2 and c(v[i - p[i]], b[0]) and c(v[i + 1], b[-1]):\n\t\t\tans += 1\n\treturn ans\n\nn, m = list(map(int, input().split()))\na = ziped(input().split())\nb = ziped(input().split())\nprint(solve(a, b, lambda x, y: x[1] == y[1] and x[0] >= y[0]))\n"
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
