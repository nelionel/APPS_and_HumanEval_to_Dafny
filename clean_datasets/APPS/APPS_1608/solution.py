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
        _SRC = "import sys\n\nmod = 10**9 + 7\n\ndef solve():\n    n = int(input())\n    a = [int(i) for i in input().split()]\n\n    cnt = [0]*(10**5 + 1)\n    pat = [0]*(10**5 + 1)\n\n    for ai in a:\n        cnt[ai] += 1\n\n    for i in range(1, 10**5 + 1):\n        for j in range(2*i, 10**5 + 1, i):\n            cnt[i] += cnt[j]\n        \n        pat[i] = (pow(2, cnt[i], mod) - 1)\n\n    for i in range(10**5, 0, -1):\n        for j in range(2*i, 10**5 + 1, i):\n            pat[i] = (pat[i] - pat[j]) % mod\n\n    ans = pat[1] % mod\n\n    print(ans)\n\ndef __starting_point():\n    solve()\n__starting_point()"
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
