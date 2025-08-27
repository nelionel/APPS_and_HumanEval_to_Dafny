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
        _SRC = "n, k = map(int, input().split())\na = set(map(int, input().split()))\nq = int(input())\n\n# def isIn(x, fm, to):\n# \tif fm >= to:\n# \t\treturn a[fm] == x\n# \tt = a[(fm+to) // 2]\n# \tif t > x:\n# \t\treturn isIn(x, fm, (fm+to) // 2 - 1)\n# \telif t < x:\n# \t\treturn isIn(x, (fm+to) // 2 + 1, to)\n# \telse:\n# \t\treturn True\n\nfor _ in range(q):\n\tx = int(input())\n\tif x in a:\n\t\tprint(1)\n\t\tcontinue\n\tfound = False\n\tfor i in range(2, k + 1):\n\t\tfor j in range(1, i // 2 + 1):\n\t\t\tfor l in a:\n\t\t\t\tt = x - l * j\n\t\t\t\tif t % (i - j) != 0:\n\t\t\t\t\tcontinue\n\t\t\t\t# if isIn(t // (i - j), 0, n - 1):\n\t\t\t\tif t // (i - j) in a:\n\t\t\t\t\tprint(i)\n\t\t\t\t\tfound = True\n\t\t\t\t\tbreak\n\t\t\tif found:\n\t\t\t\tbreak\n\t\tif found:\n\t\t\tbreak\n\tif not found:\n\t\tprint(-1)"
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
