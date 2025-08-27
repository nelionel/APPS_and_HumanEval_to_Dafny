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
        _SRC = "import functools, operator\nm = int(input())\np = [int(x) for x in input().split()]\nP = {}\nn = 1\nfor i in p:\n    P[i] = P.get(i, 0) + 1\n    n = n * i % 1000000007\ndv = functools.reduce(operator.mul, (l + 1 for l in list(P.values())))\nprod = 0;\n#n = functools.reduce(operator.mul, (pow(p,i,1000000007) for p,i in P.items()))\nif dv & 1:\n    #prod = pow(int(n**0.5), dv, 1000000007)\n    prod = pow(int(functools.reduce(operator.mul, (pow(p,i//2,1000000007) for p,i in list(P.items())))), dv, 1000000007)\n    #prod = pow(int(n**0.5), dv, 1000000007);\nelse:\n    #prod = pow(n, dv//2, 1000000007)\n    #prod = pow(functools.reduce(operator.mul, p), dv//2, 1000000007)\n    prod = pow(n, dv//2, 1000000007)\nprint(prod % 1000000007)\n\n"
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
