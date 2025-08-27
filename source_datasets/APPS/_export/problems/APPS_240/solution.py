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
        _SRC = "import math\nfrom collections import Counter\n\ns = list(map(int, input()))\nsubstr = input().rstrip()\nt = list(map(int, substr))\n\nm = len(s)\nx, y = 0, m\nz = (x + y) // 2\nwhile z != x:\n    if z + math.floor(math.log10(z)) + 1 <= m:\n        x = z\n    else:\n        y = z\n    z = (x + y)//2\nm1 = z\nk = math.floor(math.log10(m1)) + 1\n\nD = Counter(s)\nD.subtract(list(map(int, str(m1))))\nD.subtract(t)\ntry:\n    c1 = min(i for i in range(1, 10) if D[i] > 0)\n    c2 = t[0]\n\n    D[c1] -= 1\n    _prefix = [c1]\n    \n    for c in range(c2):\n        _prefix += [c] * D[c]\n    _suffix = []\n    for c in range(c2 + 1, 10):\n        _suffix += [c] * D[c]\n    num = ''.join([str(c2)] * D[c2])\n    prefix = ''.join(map(str, _prefix))\n    suffix = ''.join(map(str, _suffix))\n\n    if c2 == 0:\n        print((min(prefix + substr + num + suffix,\n                  prefix + num + substr + suffix)))\n    else:\n        D[c1] += 1\n        st = []\n        for c in range(10):\n            st += [c] * D[c]\n        print((min(prefix + substr + num + suffix,\n                  prefix + num + substr + suffix,\n                  substr + ''.join(map(str, st)))))\nexcept ValueError:\n    print(substr + '0'*D[0])\n"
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
