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
        _SRC = "mod = 10**9 + 7\nn = int(input())\nfiveFac = 120\n\ndef solve(a) : \n\tab2 = a/2\n\treturn nC5(ab2 - 1)\n\n\ndef nC5(k) : \n\tres = (k-4)*(k)*(k-1)*(k-2)*(k-3)\n\tres = res/120\n\treturn res\n\nif n < 13 : \n\tprint(0)\nelif n == 13 :\n\tprint(1)\n\nelse : \n\ta7Max = n-12 + 1\n\tif n%2 == 1 : \n\t\tans = 0\n\t\tfor a7 in range(1,a7Max,2) : \n\t\t\trest = n - a7\n\t\t\tans += solve(rest)\n\t\t\tans = ans%mod\n\t\tprint(ans%mod)\n\n\telse : \n\t\tans = 0\n\t\tfor a7 in range(2,a7Max,2) : \n\t\t\trest = n - a7\n\t\t\tans += solve(rest)\n\t\t\tans = ans%mod\n\t\tprint(ans%mod)"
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
