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
        _SRC = "def main():\n    import sys\n    input = sys.stdin.readline\n    \n    n = int(input())\n    arr = list(map(int, input().split()))\n    \n    dct = {}\n    for x in arr:\n        dct[x] = 0\n    \n    i = 0\n    while i != n and dct[arr[i]] == 0:\n        dct[arr[i]] = 1\n        i += 1\n    \n    if i == n:\n        print(0)\n        return 0\n    \n    j = n - 1\n    while dct[arr[j]] == 0:\n        dct[arr[j]] = 1\n        j -= 1\n    \n    ans = j - i + 1\n    \n    for k in range(i - 1, -1, -1):\n        dct[arr[k]] -= 1\n        while dct[arr[j]] == 0:\n            dct[arr[j]] = 1\n            j -= 1\n        ans = min(ans, j - (k - 1))\n    \n    print(ans)\n    \n    return 0\n\nmain()"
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
