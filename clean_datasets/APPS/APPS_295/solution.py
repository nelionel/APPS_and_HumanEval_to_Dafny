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
        _SRC = "from math import sqrt\n\ndef phi(u):\n\tans = u\n\tfor i in range(2, int(sqrt(n)) + 1):\n\t\tif u % i == 0:\n\t\t\twhile u % i == 0:\n\t\t\t\tu = u / i\n\t\t\tans = ans - int(ans / i)\n\tif n > 1:\n\t\tans = ans - int(ans / n)\n\treturn ans\n\ndef binpow(u, a, mod):\n\tans = 1\n\tif a == 0:\n\t\treturn 1;\n\twhile a > 0:\n\t\tif a % 2 == 0:\n\t\t\tu = (u ** 2) % mod\n\t\t\ta = int(a / 2)\n\t\telse :\n\t\t\tans = (ans * u) % mod\n\t\t\ta = a - 1\n\treturn int(ans)\n\nn = int(input())\n\nb1 = 1\nb2 = 0\nnn = n\nfor i in range(2, int(sqrt(n)) + 1):\n\tif n%i == 0 :\n\t\twhile nn % i == 0:\n\t\t\tb1 = b1 * i\n\t\t\tnn = nn / i\n\t\tb2 = int(n / b1)\n\t\tbreak\n\nif b2 < 2:\n\tprint(\"NO\")\n\treturn\na1 = b1 - binpow(b2, phi(b1) - 1, b1)\na2 = b2 - int((a1*b2+1)/b1)\nprint(\"YES\")\nprint(2)\nprint(a1, b1)\nprint(a2, b2)\n"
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
