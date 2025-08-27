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
        _SRC = "'''input\n5\n4\n1 2 3 4\n3\n1 3 2\n5\n1 2 3 5 4\n1\n1\n5\n3 2 1 5 4\n\n'''\nimport sys\nfrom collections import defaultdict as dd\nfrom itertools import  permutations as pp\nfrom itertools import combinations as cc\nfrom collections import Counter as ccd\nfrom random import randint as rd\nfrom bisect import bisect_left as bl\nfrom  heapq import heappush as hpush\nfrom heapq import heappop as hpop\nmod=10**9+7\n\ndef ri(flag=0):\n\tif flag==0:\n\t\treturn [int(i) for i in sys.stdin.readline().split()]\n\telse:\n\t\treturn int(sys.stdin.readline())\n\n\n\nfor _ in range(ri(1)):\n\tn = ri(1)\n\ta= ri()\n\tidx = a.index(1)\n\n\tcheck1 = 1\n\tcheck2 =1\n\tfor i in range(n):\n\t\tif a[(idx+i)%n] == i+1:\n\t\t\tpass\n\t\telse:\n\t\t\tcheck1=0\n\ta=a[::-1]\n\tidx = a.index(1)\n\tfor i in range(n):\n\t\tif a[(idx+i)%n] == i+1:\n\t\t\tpass\n\t\telse:\n\t\t\tcheck2=0\n\n\tif check1==1 or check2==1:\n\t\tprint(\"YES\")\n\telse:\n\t\tprint(\"NO\")"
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
