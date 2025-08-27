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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n\n    N = int(input())\n    A = list(map(int, input().split()))\n\n    S = -1\n    for mid in range(N):\n        ans = [0] * N\n        ans[mid] = A[mid]\n        prev = A[mid]\n        for j in range(mid-1, -1, -1):\n            ans[j] = min(prev, A[j])\n            prev = ans[j]\n        prev = A[mid]\n        for j in range(mid+1, N):\n            ans[j] = min(prev, A[j])\n            prev = ans[j]\n        if sum(ans) > S:\n            S = sum(ans)\n            ans_best = ans\n    print(*ans_best)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
