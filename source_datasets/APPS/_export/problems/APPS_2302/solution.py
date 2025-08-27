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
        _SRC = "import sys\nfrom collections import Counter\nreadline = sys.stdin.readline\n\nN = int(readline())\nA = list(map(int, readline().split()))\ngeta = 10**9+7\n\nQ = int(readline())\nC = Counter()\n\nAns = [sum(A)] + [0]*Q\nA = [0] + A\ntable = [geta] + [0]*N\nfor qu in range(1, Q+1):\n    s, t, u = list(map(int, readline().split()))\n    vn = s*geta + t\n    res = 0\n    cv = C[vn]\n    if u != cv:\n        if table[cv] <= A[cv]:\n            res = 1\n        table[cv] -= 1\n        if table[u] < A[u]:\n            res -= 1\n        table[u] += 1\n    C[vn] = u\n    Ans[qu] = Ans[qu-1] + res\nprint('\\n'.join(map(str, [max(1, a) for a in Ans[1:]])))\n"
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
