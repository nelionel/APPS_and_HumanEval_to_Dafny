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
        _SRC = "import math as ma\nimport sys\nfrom decimal import Decimal as dec\nfrom itertools import permutations\n\n\ndef li():\n\treturn list(map(int , input().split()))\n\n\ndef num():\n\treturn map(int , input().split())\n\n\ndef nu():\n\treturn int(input())\n\n\nt=nu()\nfor it in range(t):\n\tk=nu()\n\ta=li()\n\ts=sum(a)\n\tzz=[]\n\tfor i in range(7):\n\t\tpp=0\n\t\tcc=k\n\t\tfor j in range(i,7):\n\t\t\tpp+=1\n\t\t\tcc-=a[j]\n\t\t\tif(cc==0):\n\t\t\t\tbreak\n\t\tif(cc==0):\n\t\t\tzz.append(pp)\n\t\t\tcontinue\n\t\tkl=cc%s\n\t\tif(kl==0):\n\t\t\tnm=cc//s-1\n\t\telse:\n\t\t\tnm=cc//s\n\t\tcc=cc-nm*s\n\t\tnm=nm*7\n\t\tpp+=nm\n\t\tfor j in range(0,7):\n\t\t\tif(cc==0):\n\t\t\t\tbreak\n\t\t\tpp+=1\n\t\t\tcc-=a[j]\n\t\tzz.append(pp)\n\tprint(min(zz))"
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
