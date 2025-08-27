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
        _SRC = "import sys\n\ndef solve():\n    n = int(input())\n    partner = [0]*(2*n)\n    pacani = []\n    for line in sys.stdin:\n        pacan, telka = [int(x) - 1 for x in line.split()]\n        partner[pacan] = telka\n        partner[telka] = pacan\n        pacani.append(pacan)\n\n    khavka = [None]*(2*n)\n    for i in range(2*n):\n        while khavka[i] is None:\n            khavka[i] = 1\n            khavka[i^1] = 2\n            i = partner[i^1]\n\n    for pacan in pacani:\n        print(khavka[pacan], khavka[partner[pacan]])\n    \nsolve()\n"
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
