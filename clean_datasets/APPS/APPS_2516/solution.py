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
        _SRC = "def main():\n    import collections\n    N, P = map(int, input().split())\n    S = input()[::-1]\n    ans = 0\n    if P == 2 or P == 5:\n        for i, s in enumerate(S):\n            if int(s) % P == 0:\n                ans += N - i\n    else:\n        mod = [0] * P\n        mod[0] = 1\n        current = 0\n        X = 1\n        for s in S:\n            current = (current + int(s) * X) % P\n            ans += mod[current]\n            mod[current] += 1\n            X = X * 10 % P\n    \n    print(ans)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
