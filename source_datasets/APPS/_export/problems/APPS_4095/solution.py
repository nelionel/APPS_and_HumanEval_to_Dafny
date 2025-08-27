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
        _SRC = "def main():\n    n, m = map(int, input().split())\n    def intCompare(x):\n        if int(x) == m:\n            return 0\n        if int(x) < m:\n            return -1\n        return 1\n    p = list(map(intCompare, input().split()))\n    ret = 0\n    ind = p.index(0)\n    tem = 0\n    ret0 = [0] * 400001\n    ret1 = [0] * 400001\n    set0 = set()\n    for i in range(ind, -1, -1):\n        tem += p[i]\n        ret0[tem] += 1\n        set0.add(tem)\n    tem = 0\n    for i in range(ind, n):\n        tem += p[i]\n        ret1[tem] += 1\n    for i in set0:\n        ret += ret0[i] * (ret1[-i] + ret1[1-i]) \n    print(ret)\n    return 0\nmain()"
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
