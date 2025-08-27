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
        _SRC = "import sys\n\n\n\ninput       = []\ninput_index = 0\n\ndef next(type, number = None):\n\tdef next():\n\t\tnonlocal input, input_index\n\t\t\n\t\t\n\t\twhile input_index == len(input):\n\t\t\tif sys.stdin:\n\t\t\t\tinput       = sys.stdin.readline().split()\n\t\t\t\tinput_index = 0\n\t\t\telse:\n\t\t\t\traise Exception()\n\t\t\t\t\n\t\t\t\t\n\t\tinput_index += 1\n\t\t\n\t\treturn input[input_index - 1]\n\t\t\n\t\t\n\tif number is None:\n\t\tresult = type(next())\n\telse:\n\t\tresult = [type(next()) for _ in range(number)]\n\t\t\n\treturn result\n\t\n\t\n\t\nn, m = next(int, 2)\niis = [next(str) for _ in range(n)]\n\n\ncount = 0\nvs = [0] * n\n\nfor j in range(m - 1, -1, -1):\n\tfor i in range(n - 1, -1, -1):\n\t\tc = iis[i][j]\n\t\t\n\t\tif c == \"W\" and vs[i] != 1:\n\t\t\tcount += 1\n\t\t\td = 1 - vs[i]\n\t\t\t\n\t\t\tfor k in range(i + 1):\n\t\t\t\tvs[k] += d\n\t\telif c == \"B\" and vs[i] != -1:\n\t\t\tcount += 1\n\t\t\td = -1 - vs[i]\n\t\t\t\n\t\t\tfor k in range(i + 1):\n\t\t\t\tvs[k] += d\n\t\t\t\t\n\t\t\t\t\nprint(count)\n"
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
