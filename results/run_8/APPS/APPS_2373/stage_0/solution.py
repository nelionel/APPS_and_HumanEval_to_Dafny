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
        _SRC = "import sys\ninput = sys.stdin.readline\nfrom collections import deque\n\n\ndef read():\n    N = int(input().strip())\n    P = list(map(int, input().strip().split()))\n    return N, P\n\n\ndef solve(N, P):\n    ans = 0\n    p = deque(P)\n    q = deque()\n    q.append(p.popleft())\n    for i in range(1, N):\n        if i == q[-1]:\n            c = q.pop()\n            q.append(p.popleft())\n            q.append(c)\n            ans += 1\n        else:\n            q.append(p.popleft())\n    if q[-1] == N:\n        c = q.pop()\n        d = q.pop()\n        q.append(c)\n        q.append(d)\n        ans += 1\n    return ans\n\n\ndef __starting_point():\n    inputs = read()\n    print((solve(*inputs)))\n\n__starting_point()"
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
