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
        _SRC = "def isPrime(n):\n\t# a prime(except 2 or 3) is of the form 6k-1 or 6k+1\n\tif n == 2 or n == 3:\n\t\treturn True\n\tif n % 2 == 0 or n % 3 == 0:\n\t\treturn False\n\ti = 5\n\tw = 2\n\tsqN = int(pow(n, .5))\n\twhile i <= sqN:\n\t\tif n % i == 0:\n\t\t\treturn False\n\t\ti += w\n\t\tw = 6 - w\n\treturn True\n\nn = int(input().strip())\narr = [0]*(n+1)\nc = 1\nfor i in range(2, n+1):\n\tif isPrime(i):\n\t\tarr[i] = c\n\t\tfor j in range(i+i, n+1, i):\n\t\t\tif not arr[j]:\n\t\t\t   arr[j] = c\n\t\tc += 1\nprint(*arr[2:])"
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
