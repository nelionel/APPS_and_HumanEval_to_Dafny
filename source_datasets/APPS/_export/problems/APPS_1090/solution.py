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
        _SRC = "def main():\n    N, K = list(map(int, input().split()))\n    S = list(input())\n    base = S[0]\n    flag = False\n    for i in range(0, N):\n        if K == 0:\n            break\n        if S[i] != base and (not flag):\n            flag = True\n            S[i] = base\n        elif S[i] != base and flag:\n            S[i] = base\n        elif S[i] == base and flag:\n            flag = False\n            K -= 1\n        else:\n            pass\n    \n    ans = 0\n    for i in range(N-1):\n        ans += S[i] == S[i+1]\n    \n    print(ans)\n  \ndef __starting_point():\n    main()\n\n__starting_point()"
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
