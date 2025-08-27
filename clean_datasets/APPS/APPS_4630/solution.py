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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    P = list(map(int, input().split()))\n    ans = [0] * n\n    for i in range(n):\n        if ans[i] == 0:\n            now = i\n            cnt = 0\n            cll = []\n            while True:\n                now = P[now] - 1\n                cnt += 1\n                cll.append(now)\n                if now == i:\n                    break\n            for u in cll:\n                ans[u] = cnt\n    print(' '.join(list(map(str, ans))))"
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
