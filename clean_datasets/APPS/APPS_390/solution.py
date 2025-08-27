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
        _SRC = "# import sys\n# sys.stdin = open(\"F:\\\\Scripts\\\\input\",\"r\")\n# sys.stdout = open(\"F:\\\\Scripts\\\\output\",\"w\")\n\n\nMOD = 10**9 + 7\nI = lambda:list(map(int,input().split()))\n\nn , a , b = I()\nl = I()\ncost = 0\nm = min(a,b)\nfor i in range(n//2):\n\tif l[i] + l[n-i-1] == 1:\n\t\tprint(-1)\n\t\treturn\n\tif l[i] == 2 and l[n - i - 1] == 2:\n\t\tcost += 2*m\n\telif l[i] == 2 or l[n - i - 1] == 2:\n\t\tif l[i] == 1 or l[n - i - 1] == 1:\n\t\t\tcost += b\n\t\telse:\n\t\t\tcost += a\nif n%2 and l[n//2] == 2:\n\tcost += m\nprint(cost)"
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
