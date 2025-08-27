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
        _SRC = "import sys\n\n\nu = []\nt = set()\n\np1 = 127\nm1 = 1000000007\n\np2 = 131\nm2 = 1000000009\n\npow1 = [1] + [0] * 600005\npow2 = [1] + [0] * 600005\n\nfor i in range(1, 600005):\n    pow1[i] = (pow1[i-1] * p1) % m1\n    pow2[i] = (pow2[i-1] * p2) % m2\n\ndef hash1(n):\n    hsh = 0\n    for i in range(len(n)):\n        hsh += pow1[i] * ord(n[i])\n        hsh %= m1\n    return hsh % m1\n\ndef hash2(n):\n    hsh = 0\n    for i in range(len(n)):\n        hsh += pow2[i] * ord(n[i])\n        hsh %= m2\n    return hsh % m2\n\na,b = list(map(int,sys.stdin.readline().split()))\n\ndef trans(n):\n    a = hash1(n)\n    b = hash2(n)\n    cyc = ['a', 'b', 'c']\n    for i in range(len(n)):\n        for x in range(3):\n            if cyc[x] == n[i]:\n                h11 = a - ord(n[i]) * pow1[i] + ord(cyc[(x+1)%3]) * pow1[i]\n                h12 = b - ord(n[i]) * pow2[i] + ord(cyc[(x+1)%3]) * pow2[i]\n                h21 = a - ord(n[i]) * pow1[i] + ord(cyc[(x+2)%3]) * pow1[i]\n                h22 = b - ord(n[i]) * pow2[i] + ord(cyc[(x+2)%3]) * pow2[i]\n                t.add((h11%m1)*m2 + h12%m2)\n                t.add((h21%m1)*m2 + h22%m2)\n\nfor i in range(a):\n    trans(sys.stdin.readline())\n\nfor j in range(b):\n    inpt = sys.stdin.readline()\n    if hash1(inpt)*m2 + hash2(inpt) in t:\n        print(\"YES\")\n    else:\n        print(\"NO\")\n"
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
