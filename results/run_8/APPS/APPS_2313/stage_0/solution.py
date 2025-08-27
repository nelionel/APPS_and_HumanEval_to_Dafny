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
        _SRC = "import sys\n\nsys.setrecursionlimit(10 ** 5)\nint1 = lambda x: int(x) - 1\np2D = lambda x: print(*x, sep=\"\\n\")\ndef II(): return int(sys.stdin.readline())\ndef MI(): return map(int, sys.stdin.readline().split())\ndef LI(): return list(map(int, sys.stdin.readline().split()))\ndef LLI(rows_number): return [LI() for _ in range(rows_number)]\ndef SI(): return sys.stdin.readline()[:-1]\n\ndef solve():\n    cs = [aa[0]]\n    for a in aa[1:]: cs.append((cs[-1] + a) % md)\n    # print(cs)\n\n    inv = pow(n, md - 2, md)\n    ans = []\n    for k in range(1, n):\n        cur = 0\n        for i in range(1, n):\n            if n - 1 - k * i < 0: break\n            cur = (cur + cs[n - 1 - k * i]) % md\n        cur = cur * inv % md\n        ans.append(cur)\n    ans.append(0)\n    print(*ans)\n\nmd=998244353\nn=II()\naa=LI()\naa.sort()\nsolve()\n"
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
