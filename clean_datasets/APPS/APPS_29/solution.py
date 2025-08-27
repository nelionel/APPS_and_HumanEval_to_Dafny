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
        _SRC = "def f(x):\n\treturn sum(x[:3]) == sum(x[3:])\n\ndef main():\n\ta = [int(i) for i in input()]\n\tif f(a):\n\t\treturn 0\n\tfor i in range(6):\n\t\tfor j in range(10):\n\t\t\tb = a[:]\n\t\t\tb[i] = j\n\t\t\tif f(b):\n\t\t\t\treturn 1\n\tfor i in range(6):\n\t\tfor j in range(i):\n\t\t\tfor k in range(10):\n\t\t\t\tfor l in range(10):\n\t\t\t\t\tb = a[:]\n\t\t\t\t\tb[i] = k\n\t\t\t\t\tb[j] = l\n\t\t\t\t\tif f(b):\n\t\t\t\t\t\treturn 2\n\treturn 3\n\nprint(main())\n\n"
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
