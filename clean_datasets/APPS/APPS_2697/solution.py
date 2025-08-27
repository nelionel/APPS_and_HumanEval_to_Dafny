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
        _SRC = "# cook your dish here\ntry:\n    def isPrime(n): \n          \n        # Corner case \n        if n <= 1 : \n            return False\n      \n        # check from 2 to n-1 \n        for i in range(2, n): \n            if n % i == 0: \n                return False\n      \n        return True\n      \n    # Function to print primes \n    def printPrime(n): \n        count = 0\n        for i in range(2, n + 1): \n            if isPrime(i): \n                count = count+1 \n        print(count)\n      \n    n = int(input())\n    printPrime(n)\nexcept:\n    pass"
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
