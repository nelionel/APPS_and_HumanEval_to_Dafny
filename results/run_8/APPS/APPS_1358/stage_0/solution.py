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
        _SRC = "import sys\nimport math\n\ndef solve():\n    k, n = list(map(int, input().split()))\n    D = {}\n    for line in sys.stdin:\n        s, a = line.split()\n        if s in D:\n            D[s].append(int(a))\n        else:\n            D[s] = [int(a)]\n\n    res = 0\n    center = 0\n    for s in D:\n        revs = s[::-1]\n        if not revs in D: continue\n        D[revs].sort()\n        D[s].sort()\n\n        if s == revs:\n            while len(D[s]) > 1 and D[s][-2] + D[s][-1] > 0:\n                center = max(center, -D[s][-2])\n                res += D[s].pop()\n                res += D[s].pop()\n\n            if len(D[s]) > 0:\n                center = max(center, D[s][-1])\n        else:\n            while (len(D[s]) > 0 and len(D[revs]) > 0 and\n                   D[s][-1] + D[revs][-1] > 0):\n                res += D[s].pop()\n                res += D[revs].pop()\n\n    return res + center\n\nprint(solve())\n"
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
