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
        _SRC = "import sys\ninput=sys.stdin.readline\nfor _ in range(int(input())):\n    n = int(input())\n    t = sorted(map(int,input().split()))\n    cur = [0]*(2*n)\n    for i in range(n):\n        low = high = t[i]\n        while low and cur[low]:\n            low -= 1\n        while cur[high]:\n            high += 1\n        if low > 0 and i:\n            lowsum = ind = j = 0\n            cur[low] = 1\n            while ind <= i:\n                if cur[j]:\n                    lowsum += abs(t[ind] - j)\n                    ind += 1\n                j += 1\n            cur[low] = 0\n            highsum = ind = j = 0\n            cur[high] = 1\n            while ind <= i:\n                if cur[j]:\n                    highsum += abs(t[ind] - j)\n                    ind += 1\n                j += 1\n            cur[high] = 0\n            if lowsum < highsum:\n                cur[low] = 1\n            else:\n                cur[high] = 1\n        else:\n            cur[high] = 1\n    ans = ind = j = 0\n    while ind < n:\n        if cur[j]:\n            ans += abs(t[ind] - j)\n            ind += 1\n        j += 1\n    print(ans)"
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
