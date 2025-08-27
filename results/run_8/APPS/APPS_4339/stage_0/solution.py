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
        _SRC = "def main():\n    import sys\n    from bisect import bisect_left\n    input = sys.stdin.readline\n\n    N = int(input())\n    A = list(map(int, input().split()))\n    B = list(map(int, input().split()))\n    C = [a-b for a, b in zip(A, B)]\n    C.sort()\n\n    ans = 0\n    for i, c in enumerate(C):\n        j = bisect_left(C, -c+1)\n        ans += N-j\n        if c > 0:\n            ans -= 1\n    print(ans // 2)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
