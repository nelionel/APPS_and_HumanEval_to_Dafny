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
        _SRC = "MOD = 10**9 + 7\n\nfrom sys import stderr\n\ndef readints():\n    return [int(fld) for fld in input().strip().split()]\n\ndef combk(n, k, MOD=MOD, tbl=[]):\n    if len(tbl) < k:\n        tbl += [0] * k + [1]\n    while n >= len(tbl):\n        tbl.append(tbl[-1] * len(tbl) * pow(len(tbl) - k, MOD-2, MOD) % MOD)\n    return tbl[n]\n\ndef main():\n    n, k = readints()\n    pairs = [readints() for _ in range(n)]\n    oplist = [p for l, r in pairs for p in (2*l, 2*r+1)]\n    oplist.sort()\n    count = total = 0\n    pos = oplist[0] // 2\n    for op in oplist:\n        if op & 1:\n            i, delta = (op+1)//2, -1\n        else:\n            i, delta = op//2, 1\n        total = (total + combk(count, k) * (i - pos)) % MOD\n        pos = i\n        count += delta\n    print(total)\n\nmain()"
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
