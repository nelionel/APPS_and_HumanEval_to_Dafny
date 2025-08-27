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
        _SRC = "import sys\nfrom collections import defaultdict\nfrom math import gcd, sqrt\n\nMAX = pow(10, 5)\n# stdin = open(\"testdata.txt\", \"r\")\nip = sys.stdin\n\nn = int(ip.readline())\n\na = list(map(int, ip.readline().split()))\ngcd_count = defaultdict(int)\n\nmain_gcd = defaultdict(int)\n\nmain_gcd[a[0]] = 1\ngcd_count[a[0]] = 1\nfor i in range(1, n):\n\tele = a[i]\n\ttemp_gcd = defaultdict(int)\n\ttemp_gcd[ele] = 1\n\tgcd_count[ele] += 1\n\tfor k, v in main_gcd.items():\n\t\ttemp = gcd(ele, k)\n\t\ttemp_gcd[temp] += v\n\t\tgcd_count[temp] += v\n\tmain_gcd = temp_gcd\n\nq = int(ip.readline())\nfor _ in range(q):\n\tk = int(ip.readline())\n\tprint(gcd_count[k])"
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
